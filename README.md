# ms-chao

Microservicio en Python (librería estándar) que responde `chao`. Solo es accesible dentro del clúster de OpenShift; lo consume [ms-hola](https://github.com/landetaedwin/ms-hola-landetaedwin).

| Endpoint | Respuesta |
|---|---|
| `GET /chao` | `chao` |
| `GET /live` | `ok` |

## Ejecutar en local

```bash
PORT=8001 python main.py
curl http://localhost:8001/chao
```

## CI/CD

Cada push a `main` ejecuta `.github/workflows/ci-cd.yml`:

1. **build**: construye la imagen y la publica en Docker Hub como `landetaedwin/ms-chao:<SHA del commit>`.
2. **deploy**: reemplaza `__IMAGE_TAG__` por ese SHA y aplica `k8s/` en OpenShift.

Secrets necesarios: `DOCKERHUB_PAT`, `OPENSHIFT_SERVER`, `OPENSHIFT_TOKEN` y `OPENSHIFT_NAMESPACE`.
