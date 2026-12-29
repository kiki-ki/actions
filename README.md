# actions

Shared GitHub Actions for kiki-ki's repositories.

## status-check

```yaml
status-check:
  runs-on: ubuntu-latest
  if: always()
  needs: [build, test]
  steps:
    - uses: kiki-ki/actions/status-check@<commit SHA>
      with:
        needs: ${{ toJSON(needs) }}
```

## go-coverage

Fails when the test coverage of a Go module is below `minimum`. The output `percent` is the coverage.

```yaml
- uses: actions/setup-go@<commit SHA>
- id: coverage
  uses: kiki-ki/actions/go-coverage@<commit SHA>
  with:
    minimum: 90
```

## go-benchmark

Runs the Go benchmarks of two commits on the same machine, and fails when the time or the number of allocations grows too much.

```yaml
- uses: actions/setup-go@<commit SHA>
- uses: kiki-ki/actions/go-benchmark@<commit SHA>
  with:
    base: ${{ github.event.pull_request.base.sha }}
```

## badge

Writes the data of a badge to the `badges` branch of the calling repository. Run it only on the default branch, in a job of its own, so that a pull request never gets permission to write.

```yaml
badge:
  if: github.event_name == 'push'
  needs: [test]
  runs-on: ubuntu-latest
  permissions:
    contents: write
  steps:
    - uses: kiki-ki/actions/badge@<commit SHA>
      with:
        name: coverage
        label: coverage
        message: ${{ needs.test.outputs.coverage }}%
```

```md
![Coverage](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/<owner>/<repo>/badges/coverage.json)
```
