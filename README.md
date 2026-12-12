# Shared Workflows

This repository is home to a wide range of caller workflows designed for interoperability across our terraform module repositories.

These platform-agnostic workflows are developed with the intent of streamlining a multitude of critical processes, such as the validation of terraform module deployments, thorough linting checks, and the automated creation of github releases.

Beyond their individual functionalities, these workflows collectively serve a bigger purpose. They form the structural backbone for maintaining good code quality, ensuring consistent deployment practices, and facilitating efficient release management across our diverse module repositories.

In doing so, they significantly enhance our operational efficiency, reduce manual error, and ensure that our development practices align with industry standards.

## Central test runner

`validate.yml` can run a module's deployment tests without a `tests/` Go module in the module repository. Set `runner: central` and the workflow builds the shared [az-cn-go-validor](https://github.com/cloudnationhq/az-cn-go-validor) runner from [`runner/`](./runner) and runs it from the module root, against its `examples/` folder.

```yaml
jobs:
  build:
    uses: cloudnationhq/terraform-azure-workflows/.github/workflows/validate.yml@main
    with:
      runner: central
      mode: single     # single | parallel | sequential | local
      test: default    # example(s) for mode single, comma-separated
    secrets: inherit
```

For a repository that holds several modules, set `working-directory` to the module folder, for example `working-directory: Modules/kv`. It works with both runners.

With one Go module here instead of one per module repository, a dependency update to validor, Terratest or their libraries is one pull request in this repository. `runner: module` (the default) keeps the current behaviour, so existing callers are unchanged.

To run the same tests locally, build the runner once and run it from the module root:

```bash
go test -C /path/to/terraform-azure-workflows/runner -c -o /tmp/validor.test .
/tmp/validor.test -test.v -test.run '^TestApplyNoError$' -examples-path=examples -example=default
```

These tests deploy real Azure resources into the subscription you are signed in to.

## Authors

Module is maintained by [these awesome contributors](https://github.com/cloudnationhq/terraform-azure-workflows/graphs/contributors).

## Contributing

We welcome contributions from the community! Whether it's reporting a bug, suggesting a new feature, or submitting a pull request, your input is highly valued.

For more information, please see our contribution [guidelines](./CONTRIBUTING.md).

## License

MIT Licensed. See [LICENSE](./LICENSE) for full details.
