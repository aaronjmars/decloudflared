# Storage

[Back to the directory](../README.md)

<a name="artifacts"></a>
## Artifacts

API-managed, Git-compatible repositories for versioned files and artifacts.

[Cloudflare product source](https://www.cloudflare.com/products/artifacts/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [GitHub Repositories](https://docs.github.com/en/rest/repos) | 9/10 | Replacement | API-managed Git repositories with templates and permission controls. |
| 2 | [GitLab Repositories](https://docs.gitlab.com/api/projects/) | 9/10 | Replacement | Repository provisioning API and standard Git access. |
| 3 | [Gitea](https://docs.gitea.com/) | 8/10 | Replacement | Lightweight Git hosting and an API for operating your own service. |
| 4 | [Forgejo](https://forgejo.org/) | 8/10 | Replacement | Self-hosted Git forge with automation APIs and scoped tokens. |
| 5 | [Bitbucket Cloud](https://developer.atlassian.com/cloud/bitbucket/rest/) | 7/10 | Replacement | Git repository APIs with Atlassian workspace administration. |

<a name="data-platform"></a>
## Basin

Data ingestion, Iceberg table catalog and analytics query services.

[Cloudflare product source](https://www.cloudflare.com/products/data-platform/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Databricks Data Intelligence Platform](https://www.databricks.com/product/data-intelligence-platform) | 9/10 | Replacement | Data ingestion, a governance catalog and managed SQL in one platform. |
| 2 | [Snowflake Iceberg Tables](https://docs.snowflake.com/en/user-guide/tables-iceberg) | 9/10 | Replacement | Managed analytics and Iceberg table integration. Select ingestion separately. |
| 3 | [AWS S3 Tables and Athena](https://aws.amazon.com/s3/features/tables/) | 8/10 | Replacement | Managed Iceberg storage and catalog integration. Add Athena for SQL and an ingestion service. |
| 4 | [Google BigLake](https://cloud.google.com/biglake) | 8/10 | Replacement | Iceberg-oriented data lake tooling with BigQuery integration. |
| 5 | [Dremio](https://www.dremio.com/platform/) | 8/10 | Replacement | SQL query engine and lakehouse catalog. Plan ingestion and storage separately. |

<a name="cache-reserve"></a>
## Cache Reserve

Persistent upstream caching that reduces requests to the origin.

[Cloudflare product source](https://www.cloudflare.com/products/cache-reserve/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [bunny.net Perma-Cache](https://docs.bunny.net/cdn/perma-cache) | 9/10 | Replacement | Persistent storage-backed cache within Bunny CDN. |
| 2 | [AWS CloudFront Origin Shield](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html) | 8/10 | Partial | Consolidates cache misses before contacting origin. Retention follows CDN caching behavior. |
| 3 | [Fastly Shielding](https://www.fastly.com/documentation/guides/concepts/shielding/) | 8/10 | Partial | A designated cache layer reduces origin fetches. Eviction remains possible. |
| 4 | [Akamai Tiered Distribution](https://techdocs.akamai.com/property-mgr/docs/tiered-distribution) | 8/10 | Partial | A mid-tier cache offloads origin requests. Verify retention for the workload. |
| 5 | [Apache Traffic Server](https://trafficserver.apache.org/) | 7/10 | Partial | Run a disk-backed caching proxy and manage its own capacity and availability. |

<a name="d1"></a>
## D1

Managed relational SQL with SQLite semantics and a serverless access model.

[Cloudflare product source](https://www.cloudflare.com/products/d1/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Turso](https://turso.tech/) | 9/10 | Replacement | SQLite-compatible managed databases with an edge-friendly client. |
| 2 | [Neon](https://neon.com/) | 8/10 | Partial | Serverless Postgres with branching. Convert SQLite schema and queries. |
| 3 | [Supabase Postgres](https://supabase.com/database) | 8/10 | Partial | Managed Postgres and a data API. Migrate from SQLite and review connection handling. |
| 4 | [PlanetScale](https://planetscale.com/) | 7/10 | Partial | Managed relational databases with scaling tools. Requires a dialect and client migration. |
| 5 | [PocketBase](https://pocketbase.io/) | 7/10 | Partial | Self-hosted SQLite-backed application backend. Plan scaling, backups and availability. |

<a name="hyperdrive"></a>
## Hyperdrive

Connection pooling and optional query acceleration for remote databases.

[Cloudflare product source](https://www.cloudflare.com/products/hyperdrive/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Prisma Accelerate](https://www.prisma.io/data-platform/accelerate) | 9/10 | Replacement | Managed pooling and caching for supported Prisma workloads. |
| 2 | [Amazon RDS Proxy](https://aws.amazon.com/rds/proxy/) | 8/10 | Partial | Managed connection pooling for supported AWS databases. Add caching separately. |
| 3 | [PgBouncer](https://www.pgbouncer.org/) | 8/10 | Partial | Direct Postgres pooling. Operate the pooler and add caching separately. |
| 4 | [Supavisor](https://github.com/supabase/supavisor) | 8/10 | Partial | Multi-tenant Postgres pooling. Managed use is tied to Supabase and other installs require operations. |
| 5 | [ProxySQL](https://proxysql.com/) | 7/10 | Partial | MySQL-oriented proxy with pooling and a query cache. Operate its infrastructure. |

<a name="k2"></a>
## K2

Durable ordered event streaming with publication, consumption and replay.

[Cloudflare product source](https://www.cloudflare.com/products/k2/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Confluent Cloud](https://www.confluent.io/confluent-cloud/) | 9/10 | Replacement | Managed Kafka with partition ordering and a connector ecosystem. |
| 2 | [Redpanda Cloud](https://www.redpanda.com/redpanda-cloud) | 9/10 | Replacement | Kafka-compatible managed event streams. |
| 3 | [Amazon MSK](https://aws.amazon.com/msk/) | 8/10 | Replacement | Managed Kafka with AWS integrations and a serverless option. |
| 4 | [Aiven for Apache Kafka](https://aiven.io/kafka) | 8/10 | Replacement | Managed Kafka on several clouds. |
| 5 | [Azure Event Hubs](https://azure.microsoft.com/en-us/products/event-hubs) | 8/10 | Replacement | Managed partitioned event streams with a Kafka endpoint. |

<a name="kv"></a>
## KV

Managed, low-latency key-value reads for distributed applications.

[Cloudflare product source](https://www.cloudflare.com/products/kv/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Upstash Redis](https://upstash.com/docs/redis/overall/getstarted) | 9/10 | Replacement | Serverless Redis API and globally replicated database options. |
| 2 | [Deno KV](https://docs.deno.com/deploy/kv/) | 8/10 | Replacement | Managed key-value storage on Deno Deploy. Review runtime and consistency semantics. |
| 3 | [Redis Cloud](https://redis.io/cloud/) | 8/10 | Replacement | Managed Redis with active-active deployment options. |
| 4 | [Amazon DynamoDB Global Tables](https://aws.amazon.com/dynamodb/global-tables/) | 8/10 | Replacement | Multi-region key-value access with DynamoDB data and capacity semantics. |
| 5 | [Google Cloud Bigtable](https://cloud.google.com/bigtable) | 7/10 | Replacement | Managed wide-column and key-value workloads. Suits larger datasets and throughput. |

<a name="queues"></a>
## Queues

Reliable asynchronous messaging with retries and background consumers.

[Cloudflare product source](https://www.cloudflare.com/products/queues/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Amazon SQS](https://aws.amazon.com/sqs/) | 9/10 | Replacement | Managed standard and FIFO queues with dead-letter support. |
| 2 | [Google Cloud Pub/Sub](https://cloud.google.com/pubsub) | 9/10 | Replacement | Managed event delivery with push and pull consumers. |
| 3 | [Azure Service Bus](https://azure.microsoft.com/en-us/products/service-bus) | 8/10 | Replacement | Managed queues and topics with dead lettering and ordering options. |
| 4 | [Upstash QStash](https://upstash.com/docs/qstash/overall/getstarted) | 8/10 | Replacement | HTTP push delivery, retries and scheduled messages. |
| 5 | [RabbitMQ](https://www.rabbitmq.com/) | 8/10 | Replacement | Flexible routing and broker queues. Run a cluster or use a managed host. |

<a name="r2"></a>
## R2

S3-compatible object storage with a focus on low outbound transfer costs.

[Cloudflare product source](https://www.cloudflare.com/products/r2/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Backblaze B2](https://www.backblaze.com/cloud-storage) | 9/10 | Replacement | S3-compatible storage with outbound transfer terms worth checking for your workload. |
| 2 | [Wasabi](https://wasabi.com/cloud-storage) | 9/10 | Replacement | S3-compatible storage. Check retention and acceptable-use terms. |
| 3 | [Tigris](https://www.tigrisdata.com/) | 8/10 | Replacement | S3-compatible object storage with global distribution. |
| 4 | [Bunny Storage](https://bunny.net/storage/) | 8/10 | Partial | Object storage paired with Bunny CDN. Confirm S3 API needs before migration. |
| 5 | [Amazon S3](https://aws.amazon.com/s3/) | 8/10 | Replacement | Broad API compatibility and ecosystem. Model outbound transfer separately. |
