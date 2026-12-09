# Network

[Back to the directory](../README.md)

<a name="advanced-certificate-manager"></a>
## Advanced Certificate Manager

Manage certificate issuance and lifecycle with custom names and deployment controls.

[Cloudflare product source](https://www.cloudflare.com/products/advanced-certificate-manager/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Fastly TLS](https://www.fastly.com/documentation/guides/getting-started/domains/securing-domains/setting-up-tls-with-certificates-fastly-manages/) | 9/10 | Replacement | Hosted certificate issuance and certificate management for edge domains. |
| 2 | [AWS Certificate Manager](https://aws.amazon.com/certificate-manager/) | 9/10 | Replacement | Managed certificates and renewal for supported AWS services. |
| 3 | [Google Cloud Certificate Manager](https://cloud.google.com/certificate-manager) | 8/10 | Replacement | Certificate maps and managed issuance for Google Cloud load balancers. |
| 4 | [DigiCert Trust Lifecycle Manager](https://docs.digicert.com/en/trust-lifecycle-manager.html) | 8/10 | Replacement | Cross-environment certificate inventory and lifecycle automation. |
| 5 | [cert-manager](https://cert-manager.io/) | 7/10 | Partial | Automate certificates on Kubernetes. You operate the control plane and ingress. |

<a name="analytics"></a>
## Analytics

Track web usage and infrastructure signals across delivered applications.

[Cloudflare product source](https://www.cloudflare.com/products/analytics/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Datadog](https://www.datadoghq.com/) | 9/10 | Replacement | Combine web experience, network, application and security telemetry. |
| 2 | [Fastly Real-Time Analytics](https://www.fastly.com/documentation/reference/api/metrics-stats/realtime/) | 8/10 | Partial | Direct edge-delivery metrics for Fastly traffic. Add web analytics as needed. |
| 3 | [Grafana Cloud](https://grafana.com/products/cloud/) | 8/10 | Partial | Build dashboards across logs, metrics and traces from connected sources. |
| 4 | [CloudFront Monitoring](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/monitoring-using-cloudwatch.html) | 8/10 | Partial | CDN metrics and alarms in CloudWatch. Bring app instrumentation for user analytics. |
| 5 | [Plausible](https://plausible.io/docs) | 7/10 | Partial | Track web usage with a lightweight dashboard. Bring separate security telemetry. |

<a name="api-shield"></a>
## API Shield

Discover, monitor and enforce security policies for public APIs.

[Cloudflare product source](https://www.cloudflare.com/products/api-shield/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Akamai API Security](https://www.akamai.com/products/api-security) | 9/10 | Replacement | API discovery, posture and behavioral analysis. Evaluate perimeter enforcement separately. |
| 2 | [Salt Security](https://salt.security/) | 9/10 | Replacement | API discovery, context and runtime threat detection. |
| 3 | [F5 Distributed Cloud API Security](https://www.f5.com/products/distributed-cloud-services/api-security) | 8/10 | Replacement | API discovery and protection across distributed deployments. |
| 4 | [Wallarm](https://docs.wallarm.com/quickstart/getting-started/) | 8/10 | Replacement | API inventory, risk visibility and traffic protection. |
| 5 | [Kong Gateway](https://konghq.com/products/kong-gateway) | 8/10 | Partial | Compose authentication, schema validation and traffic policies. Add discovery and analytics as needed. |

<a name="argo-smart-routing"></a>
## Argo Smart Routing

Improve performance by optimizing routes between the network edge and origin.

[Cloudflare product source](https://www.cloudflare.com/products/argo-smart-routing/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Akamai SureRoute](https://techdocs.akamai.com/property-mgr/docs/sureroute-beh) | 9/10 | Replacement | Optimizes edge-to-origin paths for suitable origin traffic. |
| 2 | [Amazon Global Accelerator](https://aws.amazon.com/global-accelerator/) | 8/10 | Replacement | Routes from anycast addresses over the AWS backbone to supported endpoints. |
| 3 | [Azure Front Door](https://azure.microsoft.com/en-us/products/frontdoor) | 8/10 | Replacement | Global HTTP delivery and origin routing over Microsoft's network. |
| 4 | [Google Cloud Global Load Balancing](https://cloud.google.com/load-balancing) | 8/10 | Replacement | Global entry point with Google network transport and origin selection. |
| 5 | [Fastly Origin Shielding](https://www.fastly.com/documentation/guides/concepts/shielding/) | 7/10 | Partial | Reduce origin hops and requests with a shield region. Uses a configured shield location. |

<a name="cdn"></a>
## CDN

Cache and deliver web content through a geographically distributed network.

[Cloudflare product source](https://www.cloudflare.com/products/cdn/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Fastly CDN](https://www.fastly.com/products/cdn) | 9/10 | Replacement | Programmable edge cache with instant purge and detailed controls. |
| 2 | [bunny.net CDN](https://bunny.net/cdn/) | 9/10 | Replacement | Straightforward CDN delivery with pull zones and origin controls. |
| 3 | [Amazon CloudFront](https://aws.amazon.com/cloudfront/) | 9/10 | Replacement | Global CDN with AWS origins and edge integrations. |
| 4 | [Akamai Ion](https://techdocs.akamai.com/delivery-mgr-rules/reference/accelerate-delivery-offload-origin-ion) | 8/10 | Replacement | Enterprise CDN and web performance optimization. |
| 5 | [Google Cloud CDN](https://cloud.google.com/cdn) | 8/10 | Replacement | Managed content caching integrated with Google's load-balancing stack. |

<a name="china-network"></a>
## China Network

Serve users in mainland China from infrastructure intended for that market.

[Cloudflare product source](https://www.cloudflare.com/products/china-network/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Alibaba Cloud CDN](https://www.alibabacloud.com/product/cdn) | 9/10 | Replacement | Mainland China delivery through a regional cloud operator. Confirm ICP requirements. |
| 2 | [Tencent Cloud CDN](https://www.tencentcloud.com/products/cdn) | 9/10 | Replacement | CDN with mainland China service options and regional configuration. |
| 3 | [Huawei Cloud CDN](https://www.huaweicloud.com/intl/en-us/product/cdn.html) | 8/10 | Replacement | China and international CDN coverage. Confirm local onboarding. |
| 4 | [CDNetworks](https://www.cdnetworks.com/) | 8/10 | Replacement | Asia-focused delivery and China acceleration services. |
| 5 | [BaishanCloud](https://www.baishancloud.com/) | 8/10 | Replacement | CDN and edge services with a China footprint. Verify contracting and local coverage. |

<a name="custom-domain-protection"></a>
## Custom Domain Protection

Protect high-value domains with registrar controls and registry lock.

[Cloudflare product source](https://www.cloudflare.com/products/custom-domain-protection/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [CSC Domain Security](https://www.cscdbs.com/en/solutions/registry-locks/) | 9/10 | Replacement | Enterprise registrar and domain portfolio protection. |
| 2 | [Markmonitor](https://www.markmonitor.com/) | 9/10 | Replacement | Corporate domain management with high-security registrar workflows. |
| 3 | [Com Laude](https://comlaude.com/) | 8/10 | Replacement | Corporate registrar and registry-lock options for eligible domains. |
| 4 | [Safenames](https://www.safenames.net/domain-names/domain-management) | 8/10 | Replacement | Corporate registrar and locking options. Confirm the process for each TLD. |
| 5 | [Gandi Corporate Services](https://news.gandi.net/en/2022/09/gandi-corporate-services-for-the-security-of-your-domain-names/) | 8/10 | Replacement | Corporate domain management with security options. Confirm registry-lock availability per TLD. |

<a name="ddos-for-web"></a>
## DDoS for Web

Mitigate HTTP-layer floods at the edge before they reach web applications.

[Cloudflare product source](https://www.cloudflare.com/products/ddos-for-web/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Akamai App & API Protector](https://www.akamai.com/products/app-and-api-protector) | 9/10 | Replacement | Application-edge protections with web attack mitigation. |
| 2 | [AWS Shield with AWS WAF](https://aws.amazon.com/shield/) | 9/10 | Replacement | Protect supported AWS edge services and add WAF rules for HTTP-layer attacks. |
| 3 | [Google Cloud Armor](https://cloud.google.com/armor) | 8/10 | Replacement | Edge mitigation and adaptive protection for supported HTTP applications. |
| 4 | [Fastly DDoS Protection](https://www.fastly.com/products/ddos-protection) | 8/10 | Replacement | Automatic edge mitigation for websites and applications behind Fastly. |
| 5 | [Imperva DDoS Protection](https://www.imperva.com/products/ddos-protection/) | 8/10 | Replacement | Managed website and network DDoS options. Review website onboarding. |

<a name="dns"></a>
## DNS

Host public authoritative DNS zones with a managed provider.

[Cloudflare product source](https://www.cloudflare.com/products/dns/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Amazon Route 53](https://aws.amazon.com/route53/) | 9/10 | Replacement | Managed authoritative DNS with rich policy-based routing. |
| 2 | [IBM NS1 Connect](https://www.ibm.com/products/ns1-connect) | 9/10 | Replacement | Authoritative DNS with traffic steering and application-aware policies. |
| 3 | [DNS Made Easy](https://dnsmadeeasy.com/) | 8/10 | Replacement | Authoritative DNS with failover options and dedicated DNS tooling. |
| 4 | [Google Cloud DNS](https://cloud.google.com/dns) | 8/10 | Replacement | Managed public and private zones with Google Cloud integration. |
| 5 | [deSEC](https://desec.io/) | 8/10 | Replacement | Free managed DNS with DNSSEC and API automation. |

<a name="email-routing"></a>
## Email Routing

Forward email sent to aliases on your domain into existing inboxes.

[Cloudflare product source](https://www.cloudflare.com/products/email-routing/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [ImprovMX](https://improvmx.com/) | 9/10 | Replacement | Domain aliases and forwarding built around existing inboxes. |
| 2 | [Forward Email](https://forwardemail.net/) | 9/10 | Replacement | Custom-domain forwarding with broader mailbox options. |
| 3 | [SimpleLogin](https://simplelogin.io/) | 8/10 | Replacement | Privacy aliases and custom domains with reply handling. |
| 4 | [addy.io](https://addy.io/) | 8/10 | Replacement | Alias forwarding with custom domains and privacy controls. |
| 5 | [Pobox at Fastmail](https://www.fastmail.com/pobox/) | 8/10 | Replacement | Email forwarding and custom-address management with account options. |

<a name="keyless-ssl"></a>
## Keyless SSL

Terminate TLS at the edge while keeping signing keys under separate control.

[Cloudflare product source](https://www.cloudflare.com/products/keyless-ssl/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [F5 BIG-IP with Network HSM](https://techdocs.f5.com/en-us/bigip-14-0-0/f5-platforms-fips-administration/network-hsm-overview.html) | 8/10 | Partial | Keep keys in an external hardware security module. Operate your own TLS edge. |
| 2 | [Envoy Private Key Providers](https://www.envoyproxy.io/docs/envoy/latest/api-v3/extensions/transport_sockets/tls/v3/common.proto) | 8/10 | Partial | Externalize private-key operations through an extension. Operate the edge and key service. |
| 3 | [NGINX OpenSSL Provider Keys](https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_certificate_key) | 7/10 | Partial | Use supported provider-backed key identifiers. Build and manage signing infrastructure. |
| 4 | [Apache mod_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslcertificatekeyfile) | 7/10 | Partial | Use an appropriate key provider or token at your own TLS edge. |
| 5 | [AWS ACM with CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html) | 5/10 | Partial | Managed certificate keys and TLS termination. Use only if AWS key custody is acceptable. |

<a name="load-balancing"></a>
## Load Balancing

Distribute traffic across origins and reroute around failed endpoints.

[Cloudflare product source](https://www.cloudflare.com/products/load-balancing/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [IBM NS1 Connect](https://www.ibm.com/products/ns1-connect) | 9/10 | Replacement | Health-aware DNS traffic steering across clouds. |
| 2 | [AWS Elastic Load Balancing](https://aws.amazon.com/elasticloadbalancing/) | 9/10 | Replacement | Managed regional application and network balancing. Add Route 53 for global steering. |
| 3 | [Azure Front Door](https://azure.microsoft.com/en-us/products/frontdoor) | 8/10 | Replacement | Global HTTP load balancing with health probes and origin failover. |
| 4 | [Google Cloud Load Balancing](https://cloud.google.com/load-balancing) | 8/10 | Replacement | Managed global application load balancing and regional network options. |
| 5 | [HAProxy](https://www.haproxy.org/) | 8/10 | Replacement | Self-managed L4 and L7 balancing with health checks. Design global failover separately. |

<a name="log-explorer"></a>
## Log Explorer

Store, query and investigate operational logs.

[Cloudflare product source](https://www.cloudflare.com/products/log-explorer/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Grafana Cloud Logs](https://grafana.com/products/cloud/logs/) | 9/10 | Replacement | Managed Loki with log querying and related Grafana dashboards. |
| 2 | [Datadog Log Management](https://www.datadoghq.com/product/log-management/) | 9/10 | Replacement | Central ingestion, search and correlation with other telemetry. |
| 3 | [Axiom](https://axiom.co/) | 8/10 | Replacement | Structured event storage and high-cardinality querying. |
| 4 | [Better Stack](https://betterstack.com/logs) | 8/10 | Replacement | Hosted log search with integrations and alerting. |
| 5 | [Elastic Observability](https://www.elastic.co/observability) | 8/10 | Replacement | Search and correlate logs with a managed or self-operated stack. |

<a name="network-flow"></a>
## Network Flow

Analyze network traffic using flow records and related telemetry.

[Cloudflare product source](https://www.cloudflare.com/products/network-flow/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Kentik](https://www.kentik.com/) | 9/10 | Replacement | Flow analytics and traffic visibility across network environments. |
| 2 | [ElastiFlow](https://www.elastiflow.com/) | 9/10 | Replacement | Collect and enrich NetFlow, sFlow and IPFIX data. |
| 3 | [Plixer Scrutinizer](https://www.plixer.com/) | 8/10 | Replacement | Flow-based network traffic analysis and visibility. |
| 4 | [Datadog Network Device Monitoring](https://docs.datadoghq.com/network_monitoring/netflow/) | 8/10 | Replacement | Unified network device telemetry. Review integration with the flows you export. |
| 5 | [AWS VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html) | 7/10 | Partial | Capture AWS network flow data. Add a query backend for investigations. |

<a name="network-interconnect"></a>
## Network Interconnect

Private physical or virtual connections between sites, clouds and network services.

[Cloudflare product source](https://www.cloudflare.com/products/network-interconnect/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Equinix Fabric](https://docs.equinix.com/fabric/) | 9/10 | Replacement | Virtual private interconnection across colocation and cloud providers. |
| 2 | [Megaport](https://www.megaport.com/) | 9/10 | Replacement | On-demand private connectivity to supported cloud and network providers. |
| 3 | [PacketFabric](https://packetfabric.com/) | 8/10 | Replacement | Network-as-a-service with private cloud connectivity. |
| 4 | [AWS Direct Connect](https://aws.amazon.com/directconnect/) | 8/10 | Replacement | Dedicated or partner-delivered private AWS connectivity. |
| 5 | [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect) | 8/10 | Replacement | Dedicated and partner paths to Google Cloud networks. |

<a name="page-shield"></a>
## Page Shield

Cloudflare's client-side security offering for third-party scripts and browser-side activity.

[Cloudflare product source](https://www.cloudflare.com/products/page-shield/)

Same shortlist as [Client-Side Security](security.md#client-side-security).

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Jscrambler](https://jscrambler.com/) | 9/10 | Replacement | Client-side script visibility and security policy enforcement. |
| 2 | [Reflectiz](https://www.reflectiz.com/) | 9/10 | Replacement | External monitoring of browser-side third parties and data exposure. |
| 3 | [Akamai Client-Side Protection & Compliance](https://techdocs.akamai.com/cloud-security/docs/page-integrity-manager) | 8/10 | Replacement | Script monitoring and policy controls for sensitive pages. |
| 4 | [HUMAN Client-Side Defense](https://docs.humansecurity.com/applications/cd-introduction) | 8/10 | Replacement | Inventory and guardrails for third-party browser scripts. |
| 5 | [Source Defense](https://sourcedefense.com/) | 8/10 | Replacement | Client-side script controls focused on sensitive user data. |

<a name="rdp"></a>
## RDP

Secure remote desktop access without directly publishing an RDP server.

[Cloudflare product source](https://www.cloudflare.com/products/rdp/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Microsoft Remote Desktop Gateway](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-plan-access-from-anywhere) | 9/10 | Replacement | Policy-controlled Windows RDP over HTTPS using a self-operated gateway. |
| 2 | [Apache Guacamole](https://guacamole.apache.org/) | 9/10 | Replacement | Clientless access to RDP sessions through a browser gateway. |
| 3 | [Teleport Windows Desktop Access](https://goteleport.com/docs/enroll-resources/desktop-access/) | 8/10 | Replacement | Identity-aware desktop access and auditing. |
| 4 | [Tailscale](https://tailscale.com/kb/1095/secure-rdp-windows) | 8/10 | Replacement | Restrict RDP to a private mesh with device identity. |
| 5 | [BeyondTrust Privileged Remote Access](https://www.beyondtrust.com/products/privileged-remote-access) | 8/10 | Replacement | Enterprise remote access with auditing and privileged access controls. |

<a name="spectrum"></a>
## Spectrum

Protect and proxy non-HTTP TCP or UDP services.

[Cloudflare product source](https://www.cloudflare.com/products/spectrum/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Akamai IP Accelerator](https://www.akamai.com/products/ip-accelerator) | 9/10 | Replacement | Managed delivery and acceleration for supported IP traffic. |
| 2 | [AWS Global Accelerator](https://aws.amazon.com/global-accelerator/) | 8/10 | Replacement | Anycast TCP and UDP acceleration to AWS endpoints with AWS network protections. |
| 3 | [Gcore DDoS Protection](https://gcore.com/ddos-protection) | 8/10 | Replacement | Protected network delivery. Confirm the proxy mode for each protocol and port. |
| 4 | [F5 Distributed Cloud DDoS Mitigation](https://docs.cloud.f5.com/docs-v2/ddos-and-transit-services/how-tos/network-firewall/l3l4-ddos-mitigation) | 8/10 | Replacement | Protect network services through cloud scrubbing. Confirm routing and proxy needs. |
| 5 | [OVHcloud Anti-DDoS](https://www.ovhcloud.com/en/security/anti-ddos/) | 7/10 | Partial | Network-layer defense for OVHcloud infrastructure. Moving the origin may be necessary. |

<a name="spectrum-for-minecraft"></a>
## Spectrum for Minecraft

Protect Minecraft servers while keeping game traffic reachable.

[Cloudflare product source](https://www.cloudflare.com/products/spectrum-for-minecraft/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [TCPShield](https://docs.tcpshield.com/premium-features/cloudflare-network) | 9/10 | Replacement | Minecraft-oriented reverse proxy. Use its default network to avoid the optional Cloudflare Spectrum integration. |
| 2 | [NeoProtect](https://neoprotect.net/) | 9/10 | Replacement | Minecraft-focused DDoS protection and proxying. |
| 3 | [Cosmic Guard](https://cosmicguard.com/) | 8/10 | Replacement | Infrastructure protection and game traffic filtering. Confirm off-network coverage. |
| 4 | [Gcore DDoS Protection](https://gcore.com/ddos-protection) | 8/10 | Replacement | Network mitigation for game traffic. Verify protocol filtering and origin setup. |
| 5 | [OVHcloud GAME DDoS Protection](https://www.ovhcloud.com/en/bare-metal/game/) | 7/10 | Partial | Game traffic protection for supported hosted hardware. |

<a name="turn-sfu"></a>
## TURN / SFU

Relay WebRTC traffic and selectively forward real-time media streams.

[Cloudflare product source](https://www.cloudflare.com/products/turn-sfu/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [LiveKit Cloud](https://livekit.io/cloud) | 9/10 | Replacement | Managed media server with WebRTC transport and TURN support. |
| 2 | [Daily](https://www.daily.co/) | 8/10 | Replacement | Managed real-time transport, rooms and SDKs. Use its call and media APIs. |
| 3 | [Agora RTC](https://www.agora.io/en/products/video-call/) | 8/10 | Replacement | Managed real-time audio and video infrastructure via Agora SDKs. |
| 4 | [Metered TURN](https://www.metered.ca/stun-turn) | 8/10 | Partial | Managed TURN and STUN. Pair with an SFU for group media forwarding. |
| 5 | [mediasoup and coturn](https://mediasoup.org/) | 7/10 | Partial | Operate an SFU and pair it with coturn for relay. Bring signaling and capacity management. |

<a name="waiting-room"></a>
## Waiting Room

Queue visitors before they reach a site during sudden demand spikes.

[Cloudflare product source](https://www.cloudflare.com/products/waiting-room/)

| Rank | Alternative | Score | Fit | What to know |
| ---: | --- | ---: | --- | --- |
| 1 | [Queue-it](https://queue-it.com/) | 9/10 | Replacement | Hosted virtual waiting room with integration options for high-demand events. |
| 2 | [CrowdHandler](https://www.crowdhandler.com/) | 9/10 | Replacement | Managed waiting rooms with configurable traffic admission. |
| 3 | [Akamai Visitor Prioritization](https://techdocs.akamai.com/cloudlets/docs/what-visitor-prioritization) | 8/10 | Replacement | Traffic admission and queue controls within Akamai delivery. |
| 4 | [Queue-Fair](https://queue-fair.com/) | 8/10 | Replacement | Hosted virtual waiting room with multiple integration options. |
| 5 | [AWS Virtual Waiting Room](https://aws.amazon.com/solutions/implementations/virtual-waiting-room-on-aws/) | 7/10 | Partial | Deployable reference solution. Own integration and operations. |
