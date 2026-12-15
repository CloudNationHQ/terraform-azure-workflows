# Changelog

## [1.20.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.19.0...v1.20.0) (2026-12-15)


### Features

* add exclude_properties input to schema validation ([#117](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/117)) ([348131a](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/348131a8eace8ac4ec9b0377e1bc2183d4f28924))
* add global schema property exclusions ([#118](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/118)) ([447a55e](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/447a55ec0bd1c8fa920a031b2dc022240261013d))
* add WAM instruction sync workflow ([#125](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/125)) ([471fcf0](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/471fcf071c4f09a28116b11a6c77fc440af68aae))
* **add-issue-to-project:** add ttye MCP repos to include pattern ([#121](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/121)) ([e25faa0](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/e25faa0a87c19e4cb773ca4be56088983018ca38))
* **add-issue-to-project:** add wam-support/wam-internal repos and switch to daily schedule ([#111](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/111)) ([36a646d](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/36a646dc5a88b23e7eed6dca7b0ff385fd83b936))
* move syn schema exclusion to central config ([#120](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/120)) ([b967d24](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/b967d24122a0321665f1bf6cb8c79b6e57cef712))
* run schema validation centrally for all modules ([#119](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/119)) ([10bab87](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/10bab8737d82022ae53ce01f8008e9f128ea2113))
* run validate with validor's runner, version set in one place ([#132](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/132)) ([d788e5b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/d788e5b7f5e1a6b8014937a74de9222c273a2f3c))
* sync WAM instructions from central standards ([#126](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/126)) ([933d6c5](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/933d6c52d9177c025e4851ae5cb77d32a8c3a384))
* upgrade tflint and add WAM convention checks ([#122](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/122)) ([d905a44](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/d905a4476f2564e47c466a3c0de62e2095887b42))


### Bug Fixes

* bump az-cn-go-diffy to v1.6.1 ([#123](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/123)) ([25328e6](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/25328e669cdff2091ddf123a38879577b55da329))
* exclude internal role assignment, secret and service principal findings for acr, kv and azuread-ds ([#124](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/124)) ([275ebb3](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/275ebb329a194993b7eaf049fde6f2df8855d6ce))
* include wam-support in instruction sync ([#127](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/127)) ([7587d1b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/7587d1bc8434f7948b1b12d23a5fa7fba175966d))
* pass example to module Makefile in lowercase ([#131](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/131)) ([cdf327b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/cdf327b5efff8af107cd95819d0ba823d1443ff8))
* recognise azapi resources in README validation ([#116](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/116)) ([685d620](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/685d620f9973af1d1ed4e59a47cd2b55b63799bb))
* recognize Databricks resources in README validation ([#129](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/129)) ([a068602](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/a06860210a11efe93b211d9a9509c1f2ab71e083))
* workflow permissions, latest actions and gomarkdown security fix ([#133](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/133)) ([c0e6602](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/c0e6602f5faea3399a4b87035dd8c3bd0ea91c75))

## [1.19.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.18.1...v1.19.0) (2026-08-11)


### Features

* add global hcl unit testing ([#110](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/110)) ([69c30bf](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/69c30bf254456103e9320b1c8fbb0dac8134a679))


### Bug Fixes

* improve reliability and observability ([#107](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/107)) ([5ef19a1](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5ef19a15143f031d6c91df93d6de7e187a7c0872))

## [1.18.1](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.18.0...v1.18.1) (2026-06-10)


### Bug Fixes

* fix several workflow issues ([#99](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/99)) ([5521ebe](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5521ebe6846c0fea0065276f017a1232177ad5f7))

## [1.18.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.17.0...v1.18.0) (2026-06-10)


### Features

* **deps:** bump actions/create-github-app-token from 2 to 3 ([#97](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/97)) ([fc9be34](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/fc9be343c1846b5c43cc6b3d05da04e98151ffa0))
* **deps:** bump azure/login from 2 to 3 ([#96](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/96)) ([60924b4](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/60924b48f22bd127a98d8ff717e95a0bbdcbc546))
* **deps:** bump dependabot/fetch-metadata from 2 to 3 ([#95](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/95)) ([065f0f1](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/065f0f1fb5557465b25675abbb7e64d4153162b0))
* **deps:** bump googleapis/release-please-action from 4 to 5 ([#98](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/98)) ([ad06653](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/ad0665345c348b7a4bdc33b374b2ab0a6ee8737a))

## [1.17.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.16.0...v1.17.0) (2026-04-23)


### Features

* add issue to project workflow yml ([#94](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/94)) ([baa5356](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/baa53564151eca42c46ee0d1dce34870d128c897))
* add secrets inherit to release workflow ([426eb3f](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/426eb3ff330c6455f407a6703c778804207cef4c))
* **deps:** bump actions/checkout from 5 to 6 ([#90](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/90)) ([81fce89](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/81fce89b3d10febe92f733a7b76d297a9c7774a5))
* **deps:** bump actions/create-github-app-token from 1 to 2 ([#92](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/92)) ([0eaa2dc](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/0eaa2dcc5fb03e9bcd1e5c12952a197045ab976e))
* **deps:** bump github.com/cloudnationhq/az-cn-go-diffy in /tests ([#88](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/88)) ([a6155f8](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/a6155f854c91181ffae2db51f61c872dc3a384c6))
* **deps:** bump hashicorp/setup-terraform from 3 to 4 ([#93](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/93)) ([cac21f4](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/cac21f4705ae2d3b8bbf851c97e7dbd90d18673a))
* small cleanup ([476a249](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/476a24968102c4d6b8b72b7ddc0ba4cb0a26f64a))
* small cleanup release workflow ([40b0492](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/40b049241e5b1c2a73ff991243a444bc38822bf3))

## [1.16.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.15.0...v1.16.0) (2025-12-05)


### Features

* **deps:** bump actions/checkout from 5 to 6 ([#86](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/86)) ([e9cc42b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/e9cc42bfd730f99fb4141295ae0f56c63b16f9f0))
* **deps:** bump github.com/cloudnationhq/az-cn-go-markparsr in /tests ([#83](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/83)) ([c148360](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/c148360bcaa3274a98bdfe64a236745c1afefdee))

## [1.15.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.14.0...v1.15.0) (2025-10-22)


### Features

* **deps:** bump terraform-linters/setup-tflint from 5 to 6 ([#81](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/81)) ([5c6ff23](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5c6ff236b2dc73740a010b692d01e30e8db72f0d))
* increment schema validator package ([#84](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/84)) ([9b6cfbb](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/9b6cfbb19d5681726e864562bdd9fe8ec98d23f0))

## [1.14.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.13.0...v1.14.0) (2025-09-10)


### Features

* **deps:** bump actions/checkout from 4 to 5 ([#74](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/74)) ([42b9052](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/42b9052ec372a0dd42e2c8f317358f9d81024a94))
* **deps:** bump actions/setup-go from 5 to 6 ([#76](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/76)) ([3ebfcfb](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/3ebfcfbd2149f972378c30b455f50b7cbad4a868))
* **deps:** bump terraform-linters/setup-tflint from 4 to 5 ([#73](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/73)) ([b3db067](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/b3db06714874c80004e40f597d785733f71acf38))
* increment schema validator package version ([#77](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/77)) ([5f2366b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5f2366bd5cdfffad38b7d306a0e942d7b00ecdca))

## [1.13.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.12.0...v1.13.0) (2025-06-25)


### Features

* add more provider prefixes markparsr package ([#69](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/69)) ([fff2179](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/fff21797d4debb2acce9f5e81b5bb385a975bf78))

## [1.12.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.11.0...v1.12.0) (2025-05-15)


### Features

* **deps:** bump github.com/cloudnationhq/az-cn-go-diffy in /tests ([#67](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/67)) ([514853d](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/514853d08d9a5c4813eb2bf49880d6f348112a71))

## [1.11.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.10.0...v1.11.0) (2025-05-15)


### Features

* **deps:** bump github.com/cloudnationhq/az-cn-go-diffy in /tests ([#65](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/65)) ([42bb891](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/42bb891b2cb7aff1aed1915ffd1b7f47c5cbdbf3))

## [1.10.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.9.1...v1.10.0) (2025-04-03)


### Features

* increment markparsr package to version 1.2.0 ([#62](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/62)) ([03ef7f4](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/03ef7f4c050a39c9f4750452e5ae0b9455cb9f10))

## [1.9.1](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.9.0...v1.9.1) (2025-04-02)


### Bug Fixes

* fix cache dependency path issue ([#60](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/60)) ([07d4f20](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/07d4f20e72ec1b9dbbfe5833d29d34850614e39f))

## [1.9.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.8.0...v1.9.0) (2025-04-02)


### Features

* cleanup comments ([#58](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/58)) ([6c013e6](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/6c013e6a142066ab125efc4abdbde5f91efc2720))

## [1.8.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.7.0...v1.8.0) (2025-04-01)


### Features

* consume schema validation package ([#56](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/56)) ([33563d2](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/33563d22574eefcb4afb788227669423684a860d))

## [1.7.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.6.0...v1.7.0) (2025-03-28)


### Features

* change addition section validation abit ([#54](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/54)) ([521c9b0](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/521c9b02f3c4a61053921e46541bcdb6b670acb8))

## [1.6.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.5.0...v1.6.0) (2025-03-18)


### Features

* change additional optional sections and files ([#52](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/52)) ([b956ad5](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/b956ad51e5f19614dc7e6df44544e9e24558364c))

## [1.5.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.4.0...v1.5.0) (2025-03-18)


### Features

* consuming markparsr package ([#50](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/50)) ([c4f69d2](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/c4f69d296b2cc92ccfa07674a374e1528f655d32))

## [1.4.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.3.2...v1.4.0) (2025-02-27)


### Features

* filter id and purely computed attributes from validation ([#48](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/48)) ([8390e79](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/8390e79280c1fea15499a425f2744bc048a42a89))

## [1.3.2](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.3.1...v1.3.2) (2025-02-24)


### Bug Fixes

* enhance github issue output ([#45](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/45)) ([756dc3b](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/756dc3bd0b5bfdb656ae9350f36ab1aefe5df349))
* replace interface with any in formatError function ([#47](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/47)) ([562e3b3](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/562e3b3f029ebd81a28976324fc8102d074b6c3f))

## [1.3.1](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.3.0...v1.3.1) (2025-02-24)


### Bug Fixes

* fix extracting repository info ([#43](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/43)) ([2cb5806](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/2cb5806542b39ff3d34ef57c1f202df4d919566b))

## [1.3.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.2.1...v1.3.0) (2025-02-24)


### Features

* **deps:** bump mvdan.cc/xurls/v2 from 2.5.0 to 2.6.0 in /tests ([#37](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/37)) ([5ebe901](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5ebe901507b4b147c2d577736a13ad24ba8ccb73))
* validate schema for submodules separately and fail on any missing items ([#42](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/42)) ([246a168](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/246a16810e6c075503e475e3e32f0d6578e2f809))

## [1.2.1](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.2.0...v1.2.1) (2024-12-02)


### Bug Fixes

* add switch statement and fix literal access to remove linting warnings ([#35](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/35)) ([0ed8c0f](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/0ed8c0fa0e26d0eacec5838d371190dbeaadbb53))

## [1.2.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.1.1...v1.2.0) (2024-11-26)


### Features

* **deps:** bump github.com/hashicorp/hcl/v2 in /tests ([#34](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/34)) ([8137e3e](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/8137e3e64836cfe461a18d115c496b626ca4894b))
* update documentation ([5b1574f](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/5b1574fbbb5ad214f90965e779c502d93548db8f))

## [1.1.1](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.1.0...v1.1.1) (2024-09-25)


### Bug Fixes

* change env variable validation tests in workflow ([#31](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/31)) ([79fdb43](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/79fdb43e3044f5278313e23c5be6a5b3e9d9ff6c))

## [1.1.0](https://github.com/CloudNationHQ/terraform-azure-workflows/compare/v1.0.0...v1.1.0) (2024-09-16)


### Features

* replaced regex with a markdown parser for better accuracy and maintainability ([#28](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/28)) ([e080cc6](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/e080cc6da79ad7ed9e19357cb78b886b2269d179))

## 1.0.0 (2024-08-28)


### Features

* add initial workflows and global testing ([72a7492](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/72a7492e358e69c230a3980156f1438a8f857fb2))
* add issue template ([3ed5a54](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/3ed5a5402da4765b1362566af8b2cf640a1cc4f0))
* change tests to include more existing files to validate ([#24](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/24)) ([0465d25](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/0465d25697fe336429d45f66d2f5ec66637d5083))
* **deps:** Bump azure/login from 1 to 2 ([#11](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/11)) ([7194ad1](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/7194ad106cdfeb7e58ef07394be6f471f32c8048))
* **deps:** bump github.com/hashicorp/hcl/v2 in /tests ([#25](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/25)) ([63a3d3e](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/63a3d3e0876eb518f0b1b122da19633125320dd2))
* **deps:** Bump google-github-actions/release-please-action from 3 to 4 ([#4](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/4)) ([f498729](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/f498729b389409f51d028efdc168d6ce37816ceb))
* update documentation ([#26](https://github.com/CloudNationHQ/terraform-azure-workflows/issues/26)) ([e74f145](https://github.com/CloudNationHQ/terraform-azure-workflows/commit/e74f145e667972c4f6b8b0c8991a5c459602cc2b))
