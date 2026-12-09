"""Build the Markdown and JSON catalog from the reviewed data files."""

import argparse
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
CATEGORIES = {
    "compute": "Compute",
    "storage": "Storage",
    "ai": "AI",
    "media": "Media",
    "security": "Security",
    "network": "Network",
    "sase": "SASE / Zero Trust",
    "additional": "Additional offerings",
}
CATALOG_URL = "https://www.cloudflare.com/products/"
DIRECTORY_URL = "https://developers.cloudflare.com/directory/"
REVIEWED = "2026-12-09"


@dataclass
class Alternative:
    name: str
    url: str
    score: int
    partial: bool
    note: str


@dataclass
class Product:
    slug: str
    name: str
    purpose: str
    url: str
    category: str
    alternatives: list[Alternative] = field(default_factory=list)
    same_ranking_as: str | None = None


def https_url(value: str) -> str:
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.hostname or re.search(r"\s", value):
        raise ValueError(f"Invalid source URL {value!r}")
    return value


def load_products() -> dict[str, Product]:
    products = {}
    for category in CATEGORIES:
        path = ROOT / "data" / f"{category}.txt"
        product = None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                if line.startswith("@ "):
                    slug, name, purpose, *source = line[2:].split("|")
                    if (
                        not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
                        or slug in products
                    ):
                        raise ValueError(f"Invalid or duplicate product ID {slug!r}")
                    if (
                        not name
                        or not purpose
                        or len(source) != int(category == "additional")
                    ):
                        raise ValueError(
                            "Expected product name and purpose, plus a source for additional offerings"
                        )
                    url = source[0] if source else f"{CATALOG_URL}{slug}/"
                    product = Product(slug, name, purpose, https_url(url), category)
                    products[slug] = product
                elif product is None:
                    raise ValueError("Expected a product heading first")
                elif (
                    line.startswith("= ")
                    and not product.same_ranking_as
                    and not product.alternatives
                ):
                    product.same_ranking_as = line[2:]
                elif not product.same_ranking_as:
                    grade, name, url, note = line.split("|")
                    if not name or not note or not re.fullmatch(r"(10|[1-9])~?", grade):
                        raise ValueError(
                            "Expected a score from 1 to 10, optional ~, name, URL and note"
                        )
                    product.alternatives.append(
                        Alternative(
                            name,
                            https_url(url),
                            int(grade.rstrip("~")),
                            grade.endswith("~"),
                            note,
                        )
                    )
                else:
                    raise ValueError(
                        "A shared ranking must be the only row for its product"
                    )
            except ValueError as error:
                raise ValueError(f"{path.name}:{number}: {error}") from error

    snapshot = (
        (ROOT / "data" / "cloudflare-products.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )
    expected = {line for line in snapshot if line and not line.startswith("#")}
    actual = {
        slug for slug, product in products.items() if product.category != "additional"
    }
    if expected != actual:
        raise ValueError(
            f"Cloudflare catalog mismatch. Missing {sorted(expected - actual)}. Extra {sorted(actual - expected)}."
        )

    for product in products.values():
        if product.same_ranking_as:
            shared = products.get(product.same_ranking_as)
            if shared is None or shared.same_ranking_as:
                raise ValueError(
                    f"{product.slug} must share a ranking with a directly scored product"
                )
            product.alternatives = list(shared.alternatives)
        if len(product.alternatives) != 5:
            raise ValueError(f"{product.slug} needs exactly five alternatives")
        if len({item.name.casefold() for item in product.alternatives}) != 5:
            raise ValueError(f"{product.slug} has duplicate alternatives")
        if len({item.url for item in product.alternatives}) != 5:
            raise ValueError(f"{product.slug} has duplicate source URLs")
        scores = [item.score for item in product.alternatives]
        if scores != sorted(scores, reverse=True):
            raise ValueError(
                f"{product.slug} alternatives must appear in descending score order"
            )
    return products


def readme(products: dict[str, Product]) -> str:
    primary_count = sum(
        product.category != "additional" for product in products.values()
    )
    alternative_count = sum(len(product.alternatives) for product in products.values())
    lines = [
        "# decloudflared",
        "",
        "Find a replacement for a Cloudflare product.",
        "",
        f"**{len(products)} products · {alternative_count} ranked options · Catalog checked {REVIEWED}**",
        "",
        (
            f"Covers {primary_count}/{primary_count} cards in the [Cloudflare product catalog]({CATALOG_URL})"
            f" plus {len(products) - primary_count} separately documented offerings from the"
            f" [Cloudflare docs]({DIRECTORY_URL}). Cloudflare also documents individual features and"
            " integrations outside this scope."
        ),
        "",
        "## Find an alternative",
        "",
        "Each product links to five scored alternatives, with a source and a reason to consider each one.",
        "",
    ]
    for category, label in CATEGORIES.items():
        lines.extend(
            [
                f"### {label}",
                "",
                "| Cloudflare product | First pick | Score |",
                "| --- | --- | ---: |",
            ]
        )
        for product in products.values():
            if product.category == category:
                choice = product.alternatives[0]
                partial = " (partial)" if choice.partial else ""
                lines.append(
                    f"| [{product.name}](comparisons/{category}.md#{product.slug})"
                    f" | {choice.name}{partial} | {choice.score}/10 |"
                )
        lines.append("")
    lines.extend(
        [
            "## How scoring works",
            "",
            (
                "Each score estimates fit for the specific job described in the comparison. Feature coverage"
                " carries the most weight, followed by deployment and migration effort, operational burden,"
                " and portability. Scores reflect editorial judgment based on public product information."
                " For ties, the order favors the option that best matches the stated use case."
            ),
            "",
            "| Score | How to read it |",
            "| --- | --- |",
            "| 10 | Closely matches the capability and migration model. |",
            "| 9 | Strong first choice for this use case, with manageable differences. |",
            "| 8 | Credible replacement with a meaningful trade-off in integration, scope or operations. |",
            "| 7 | Useful replacement for narrower needs or with substantial setup. |",
            "| 5-6 | Covers part of the job or requires an architectural compromise. |",
            "| 1-4 | Limited overlap with the stated use case. |",
            "",
            (
                "**Partial** flags options that cover only part of the job or require extra components."
                " The same provider can score differently for different products. Page Shield and Secure Web"
                " Gateway share ratings with the corresponding Client-Side Security and Gateway offerings."
            ),
            "",
            "## Use the data",
            "",
            (
                "Read [catalog.json](catalog.json) for structured data and [data/](data/) for the editable source."
                " The product snapshot records the card IDs in Cloudflare's catalog on the review date."
            ),
            "",
            (
                "Edit the applicable category file and run `python3 catalog.py` with Python 3.10 or later."
                " Run `python3 catalog.py --check` to validate coverage, ranking order and generated output."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def comparison(category: str, products: dict[str, Product]) -> str:
    lines = [
        f"# {CATEGORIES[category]}",
        "",
        "[Back to the directory](../README.md)",
        "",
    ]
    for product in products.values():
        if product.category != category:
            continue
        lines.extend(
            [
                f'<a name="{product.slug}"></a>',
                f"## {product.name}",
                "",
                product.purpose,
                "",
                f"[Cloudflare product source]({product.url})",
                "",
            ]
        )
        if product.same_ranking_as:
            shared = products[product.same_ranking_as]
            lines.extend(
                [
                    f"Same shortlist as [{shared.name}]({shared.category}.md#{shared.slug}).",
                    "",
                ]
            )
        lines.extend(
            [
                "| Rank | Alternative | Score | Fit | What to know |",
                "| ---: | --- | ---: | --- | --- |",
            ]
        )
        for rank, option in enumerate(product.alternatives, 1):
            fit = "Partial" if option.partial else "Replacement"
            lines.append(
                f"| {rank} | [{option.name}]({option.url}) | {option.score}/10 | {fit} | {option.note} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="validate without rewriting files"
    )
    args = parser.parse_args()
    try:
        products = load_products()
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    payload = {
        "catalog_url": CATALOG_URL,
        "directory_url": DIRECTORY_URL,
        "reviewed": REVIEWED,
        "products": [asdict(product) for product in products.values()],
    }
    outputs = {
        ROOT / "README.md": readme(products),
        ROOT / "catalog.json": json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
    }
    for category in CATEGORIES:
        outputs[ROOT / "comparisons" / f"{category}.md"] = comparison(
            category, products
        )

    stale = []
    for path, content in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        parser.exit(1, f"Run python3 catalog.py to update {', '.join(stale)}\n")

    total = sum(len(product.alternatives) for product in products.values())
    print(f"Catalog valid. {len(products)} products, {total} ranked alternatives.")


if __name__ == "__main__":
    main()
