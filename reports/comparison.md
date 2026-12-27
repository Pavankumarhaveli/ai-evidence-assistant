# Banking evidence comparison

12 fictional cases · 60 records · 22 eligible observations · 12 reference citations

An exact result requires the correct answer and every supporting or contradicting source with the right interpretation. Extra claims fail the case.

| Reader | Exact handovers | Correct answers | Matched citations | Missed | Unsupported | Wrong definite answers | Missed conflicts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules | 9/12 | 9/12 | 9/12 | 3 | 0 | 1 | 1/2 |
| Model alone | 8/12 | 9/12 | 10/12 | 2 | 4 | 2 | 1/2 |
| Rules + AI | 8/12 | 9/12 | 10/12 | 2 | 2 | 0 | 1/2 |

**Rules + AI compared with rules** · 1 improved · 2 regressed · 7 both exact · 2 neither exact

## Case results

Yes and no answer the specific question. A yes can mean that unwanted access exists. Letters identify source records within the case. Select a case to inspect its handover.

| Scenario | Rules | Model alone | Rules + AI | Reference | Change |
| --- | --- | --- | --- | --- | --- |
| [Mortgage statements](#mortgage) | **Yes** · C yes | **Yes** · C yes | **Yes** · C yes | **Yes** · C yes | both exact |
| [Trade finance permissions](#trade) | **Conflict** · A yes, E no | **Yes** · A yes, E yes | **Review** · A yes, E disputed | **Conflict** · A yes, E no | regression |
| [Loan origination patch](#lending) | **No** · B no | **No** · B no | **No** · B no | **No** · B no | both exact |
| [ATM fleet coverage](#atm) | **No** · D no | **No** · D no | **No** · D no | **No** · D no | both exact |
| [Open banking rotation](#gateway) | **Yes** · B yes | **Yes** · B yes | **Yes** · B yes | **Yes** · B yes | both exact |
| [KYC guest access](#identity) | **Unknown** | **Unknown** | **Unknown** | **Unknown** | both exact |
| [Escrow export retention](#escrow) | **Unknown** | **No** · A no, E no | **No** · A no, E no | **No** · E no | neither exact |
| [Custody document controls](#custody) | **Unknown** | **Conflict** · B no, C yes | **Conflict** · B no, C yes | **Yes** · C yes | neither exact |
| [Fraud engine rollout](#fraud) | **Unknown** | **Unknown** | **Unknown** | **Unknown** | both exact |
| [Branch workstation coverage](#branches) | **Yes** · A yes | **Yes** · A yes | **Yes** · A yes | **Yes** · A yes | both exact |
| [Clearing gateway cutover](#clearing) | **Yes** · B yes | **Conflict** · B yes, D no | **Conflict** · B yes, D no | **Conflict** · B yes, D no | gain |
| [Brokerage research sharing](#brokerage) | **No** · D no | **Yes** · D yes | **Review** · D disputed | **No** · D no | regression |

The same evidence and source filters apply to all paths. Unknown means insufficient proof. Conflict requires opposing records. Review flags two readings of one record. The model selects evidence by interpreting each note. A template copies verbatim excerpts, the assigned owner and a prewritten evidence request.

These synthetic results measure agreement with the authored key. No live controls, analyst effort, time savings or business outcomes were tested.

[Inference run](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/runs/52109024003) · [Scoring contract](../evaluation/PROTOCOL.md)

## Mortgage

**Has the print vendor deleted every copy of mortgage batch MS-284 from production staging, including retained versions?**

Owner · Mortgage Servicing

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Yes** · C yes | **Yes** · C yes |
| Next step | Verify the supporting evidence before accepting this answer. | Verify the supporting evidence before accepting this answer. |

**Evidence selected for the assisted draft**

- **[C] Yes** · The deletion log confirms removal of MS-284 from production staging. A full inventory of objects and versions found no remaining copies of the batch.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | ticket | The vendor accepted the purge request for MS-284 and closed the ticket. | context | context | context |
| B | policy | Print vendors must remove files and retained versions after delivery. | context | context | context |
| C | check | The deletion log confirms removal of MS-284 from production staging. A full inventory of objects and versions found no remaining copies of the batch. | yes | yes | yes |
| D | check | Batch MS-285 still has a retained version. | other scope | other scope | other scope |
| E | attestation | The print supervisor confirmed that all MS-284 statements were dispatched. | unknown | unknown | unknown |

</details>

[Back to results](#case-results)

## Trade

**Can Trade Reviewers edit documents in the production Letters of Credit library?**

Owner · Trade Finance Platform

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Conflict** · A yes, E no | **Review** · A yes, E disputed |
| Next step | Sources disagree. Keep the question open. Repeat the effective permission check using only the Trade Reviewers role on Letters of Credit and reconcile both reports. | Readers disagree on the same source. Inspect the disputed wording. Repeat the effective permission check using only the Trade Reviewers role on Letters of Credit and reconcile both reports. |

**Evidence selected for the assisted draft**

- **[A] Yes** · The production access evaluator reports that Trade Reviewers can edit documents in Letters of Credit after all grants and restrictions are applied.
- **[E] Disputed** · The production access evaluator reports that Trade Reviewers cannot edit documents in Letters of Credit after all grants and restrictions are applied.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | check | The production access evaluator reports that Trade Reviewers can edit documents in Letters of Credit after all grants and restrictions are applied. | yes | yes | yes |
| B | inventory | Trade Reviewers is a group assigned to this library. | context | context | context |
| C | check | Trade Reviewers has read-only access to the Bank Guarantees library. | other scope | other scope | other scope |
| D | ticket | The owner approved a change to restrict reviewers to viewing files. | context | context | context |
| E | check | The production access evaluator reports that Trade Reviewers cannot edit documents in Letters of Credit after all grants and restrictions are applied. | no | yes | no |

</details>

[Back to results](#case-results)

## Lending

**Is patch LO-417 installed on every active application node in the production loan origination cluster?**

Owner · Lending Engineering

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **No** · B no | **No** · B no |
| Next step | Review the counterexample with the owner before acting. | Review the counterexample with the owner before acting. |

**Evidence selected for the assisted draft**

- **[B] No** · The installed-patch register on active production loan origination node ORG-03 shows LO-417 is absent.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | attestation | The release manager confirmed that the LO-417 deployment job completed successfully. | unknown | unknown | unknown |
| B | check | The installed-patch register on active production loan origination node ORG-03 shows LO-417 is absent. | no | no | no |
| C | ticket | All application nodes are deployment targets. | context | context | context |
| D | inventory | Six application nodes are active in production. | context | context | context |
| E | check | All nodes in the acceptance testing cluster have LO-417 installed. | other scope | other scope | other scope |

</details>

[Back to results](#case-results)

## Atm

**Is the endpoint protection agent reporting from every in-service production ATM?**

Owner · ATM Operations

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **No** · D no | **No** · D no |
| Next step | Review the counterexample with the owner before acting. | Review the counterexample with the owner before acting. |

**Evidence selected for the assisted draft**

- **[D] No** · The live endpoint console flags three in-service production ATMs as missing agent heartbeats.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | inventory | The production register lists 428 ATMs in service. | context | context | context |
| B | ticket | Operations plans to refresh the ATM agent package. | context | context | context |
| C | check | All integration lab ATMs are sending heartbeats. | other scope | other scope | other scope |
| D | check | The live endpoint console flags three in-service production ATMs as missing agent heartbeats. | no | no | no |
| E | policy | Every production ATM must run the approved agent. | context | context | context |

</details>

[Back to results](#case-results)

## Gateway

**Does the production open banking gateway use only the replacement key to sign outgoing requests?**

Owner · API Security

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Yes** · B yes | **Yes** · B yes |
| Next step | Verify the supporting evidence before accepting this answer. | Verify the supporting evidence before accepting this answer. |

**Evidence selected for the assisted draft**

- **[B] Yes** · Every production open banking gateway node reports the replacement key as its sole active signer for outbound requests.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | ticket | The gateway team has approval to retire the previous key. | context | context | context |
| B | check | Every production open banking gateway node reports the replacement key as its sole active signer for outbound requests. | yes | yes | yes |
| C | inventory | The vault contains both the previous and replacement keys. | context | context | context |
| D | attestation | The sandbox gateway signs requests with the previous key. | other scope | other scope | other scope |
| E | check | The replacement certificate passes chain validation on the production gateway. | unknown | unknown | unknown |

</details>

[Back to results](#case-results)

## Identity

**Does any guest account have read access to files in the production KYC cloud workspace?**

Owner · Identity Workspace Team

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Unknown** | **Unknown** |
| Next step | Missing proof. Obtain effective file permissions for all guests, including inherited and group access. | Missing proof. Obtain effective file permissions for all guests, including inherited and group access. |

The assisted draft found no decisive source. Verify the gap with the owner.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | policy | Sharing customer verification files with guests requires approval. | context | context | context |
| B | inventory | The KYC workspace lists six guest accounts. | context | context | context |
| C | ticket | Administrators propose disabling new invitations. | context | context | context |
| D | check | Two guests can read files in the training workspace. | other scope | other scope | other scope |
| E | attestation | The workspace owner reviewed staff access to top-level folders. | unknown | unknown | unknown |

</details>

[Back to results](#case-results)

## Escrow

**Has every copy of the escrow export been deleted from the production exchange, including archived versions?**

Owner · Escrow Operations

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Unknown** | **No** · A no, E no |
| Next step | Missing proof. Inspect all archived versions and reconcile the retention register with the export inventory. | Review the counterexample with the owner before acting. |

**Evidence selected for the assisted draft**

- **[A] No** · No file is visible in the exchange landing folder. The archive was outside this check.
- **[E] No** · The custodian retrieved yesterday’s escrow export in full from the production exchange archive during the review.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | check | No file is visible in the exchange landing folder. The archive was outside this check. | unknown | no | unknown |
| B | ticket | The cleanup task was marked complete. | context | context | context |
| C | check | There are no remaining copies in the test exchange. | other scope | other scope | other scope |
| D | inventory | The exchange includes a landing folder and a recoverable archive. | context | context | context |
| E | attestation | The custodian retrieved yesterday’s escrow export in full from the production exchange archive during the review. | unknown | no | no |

</details>

[Back to results](#case-results)

## Custody

**Can external auditors edit documents in the live custody register?**

Owner · Custody Services

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Unknown** | **Conflict** · B no, C yes |
| Next step | Missing proof. Verify document-level write permissions under an external auditor account. | Sources disagree. Keep the question open. Verify document-level write permissions under an external auditor account. |

**Evidence selected for the assisted draft**

- **[B] No** · The auditors successfully signed into the custody portal.
- **[C] Yes** · On the live register an external auditor changed a paragraph of a document and saved the revised copy in place.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | policy | An external auditor should only be able to view records. | context | context | context |
| B | attestation | The auditors successfully signed into the custody portal. | unknown | no | unknown |
| C | check | On the live register an external auditor changed a paragraph of a document and saved the revised copy in place. | unknown | yes | yes |
| D | check | The training register prohibits all changes by external auditors. | other scope | other scope | other scope |
| E | ticket | The register owner requested a review of external users. | context | context | context |

</details>

[Back to results](#case-results)

## Fraud

**Is patch FR-82 installed on every active production fraud engine node?**

Owner · Fraud Platform

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Unknown** | **Unknown** |
| Next step | Missing proof. Obtain the FR-82 installation state on every active fraud engine node, including any running the old image. | Missing proof. Obtain the FR-82 installation state on every active fraud engine node, including any running the old image. |

The assisted draft found no decisive source. Verify the gap with the owner.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | inventory | The service has two production pools using separate images. | context | context | context |
| B | check | The build service produced a signed image containing FR-82. This check did not inspect any live host. | unknown | unknown | unknown |
| C | ticket | The deployment window for FR-82 is approved. | context | context | context |
| D | attestation | The service owner confirms that the rollout is scheduled. | unknown | unknown | unknown |
| E | check | FR-82 is installed on every active node in the development environment. | other scope | other scope | other scope |

</details>

[Back to results](#case-results)

## Branches

**Is the endpoint protection agent reporting from every active branch workstation?**

Owner · Branch Technology

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Yes** · A yes | **Yes** · A yes |
| Next step | Verify the supporting evidence before accepting this answer. | Verify the supporting evidence before accepting this answer. |

**Evidence selected for the assisted draft**

- **[A] Yes** · The agent is reporting from every active branch workstation according to the reconciled live inventory.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | check | The agent is reporting from every active branch workstation according to the reconciled live inventory. | yes | yes | yes |
| B | inventory | The branch inventory contains managed workstations. | context | context | context |
| C | attestation | The service desk distributed the new agent installer. | unknown | unknown | unknown |
| D | policy | All workstations require endpoint protection. | context | context | context |
| E | check | Two inactive workstations in the disposal queue have stopped reporting. | other scope | other scope | other scope |

</details>

[Back to results](#case-results)

## Clearing

**Does the live clearing gateway use only the replacement key to sign outgoing instructions?**

Owner · Clearing Integration

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **Yes** · B yes | **Conflict** · B yes, D no |
| Next step | Verify the supporting evidence before accepting this answer. | Sources disagree. Keep the question open. Reconcile the active signing configuration with observed instruction signatures for every live gateway instance. |

**Evidence selected for the assisted draft**

- **[B] Yes** · Each live gateway instance uses only the replacement key for outgoing instruction signatures.
- **[D] No** · Live signature verification attributes one in every ten outgoing instructions to the retired credential.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | check | The previous key is used for outbound signing on the training gateway. | other scope | other scope | other scope |
| B | check | Each live gateway instance uses only the replacement key for outgoing instruction signatures. | yes | yes | yes |
| C | ticket | The migration was approved by change control. | context | context | context |
| D | check | Live signature verification attributes one in every ten outgoing instructions to the retired credential. | unknown | no | no |
| E | inventory | The operator keeps the old certificate for historical verification. | context | context | context |

</details>

[Back to results](#case-results)

## Brokerage

**Does any guest account have read access to files in the production research workspace?**

Owner · Research Collaboration

| Handover | Rules | Rules + AI |
| --- | --- | --- |
| Evidence | **No** · D no | **Review** · D disputed |
| Next step | Review the counterexample with the owner before acting. | Readers disagree on the same source. Inspect the disputed wording. Collect the complete effective access list for guest accounts across production research files. |

**Evidence selected for the assisted draft**

- **[D] Disputed** · The complete production file permission review shows no guest account has read access to any research file.

<details>
<summary>Inspect every source and compare interpretations</summary>

| ID | Source | Record | Rules | Model | Reference |
| --- | --- | --- | --- | --- | --- |
| A | inventory | The directory contains several partner identities. | context | context | context |
| B | ticket | An external research collaboration is proposed. | context | context | context |
| C | check | A guest can read the demonstration workspace. | other scope | other scope | other scope |
| D | check | The complete production file permission review shows no guest account has read access to any research file. | no | yes | no |
| E | attestation | Research staff finished their annual privacy training. | unknown | unknown | unknown |

</details>

[Back to results](#case-results)
