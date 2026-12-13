# GitHub ARC secrets

Fleet does not create the GitHub App credentials. Create the secret before the scale set chart applies:

```bash
kubectl --context nprd-apps create namespace arc-runners --dry-run=client -o yaml | kubectl --context nprd-apps apply -f -

kubectl --context nprd-apps -n arc-runners create secret generic arc-github-app \
  --from-literal=github_app_id='<APP_ID>' \
  --from-literal=github_app_installation_id='<INSTALLATION_ID>' \
  --from-file=github_app_private_key=./arc-runner-controller-dkai.pem
```

The org App is `arc-runner-controller-dkai`. Do not commit the PEM or secret YAML.
