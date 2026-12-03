# Kubernetes Ingress API removal in v1.22

## Removed API versions

The extensions/v1beta1 and networking.k8s.io/v1beta1 API versions of Ingress are no longer served as of Kubernetes v1.22.

## Migration

Migrate manifests and API clients to use the networking.k8s.io/v1 API version, available since Kubernetes v1.19.

All existing persisted objects are accessible via the new API.

## Notable changes

- spec.backend is renamed to spec.defaultBackend.
- The backend serviceName field is renamed to service.name.
- Numeric backend servicePort fields are renamed to service.port.number.
- String backend servicePort fields are renamed to service.port.name.
- pathType is now required for each specified path. Options are Prefix, Exact, and ImplementationSpecific.