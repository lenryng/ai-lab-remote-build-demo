# UE-03 GitHub Actions synthetic demo

Non-sensitive synthetic source used only for the UE-03 remote-build demonstration.
No credentials, customer data, private repositories or real product code.

Local test:

```sh
python3 -m unittest discover -s app -p "test_*.py" -v
```

Remote workflow: `.github/workflows/ue03-demo-build.yml` (`workflow_dispatch`, ubuntu-latest,
contents: read only, uploads `ue03-demo-dist` artifact).
