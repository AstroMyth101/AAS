---
name: docker-safety
description: Review a Docker build, Compose service, or cleanup request for its effects on host files, networks, and persistent data. Use when deciding how to run or remove task-owned containers.
---

# Docker safety

Start with the effective engine context and the files that define the service. A bind mount refers to a path on the daemon's host. Record which directory the process can read or change, who owns that data, and whether the service actually needs it. A different Docker context can change that answer even when the Compose file stays the same.

## Before running

- Inspect the Dockerfile, build context, ignore rules, and Compose overrides. Use `docker compose config --quiet` for a syntax and configuration check. When inspecting expanded values, keep credentials and private environment values out of reports.
- Check each mount's source, destination, access mode and lifetime. For static inputs, prefer a narrow read-only mount. Treat an engine socket, privileged mode, devices, or host namespaces as access to the underlying host and check the task's authorization before proceeding.
- Check which interfaces receive published ports. A test service intended only for the local machine can bind to loopback. Identify who can reach an externally published service.
- Keep credentials out of image layers and build arguments. Check which files enter the build context and which values the image or logs will retain.

[Example Compose file](examples/compose.yaml) serves a disposable web page on loopback. Its `html` directory contains only example content. From the example directory, run `docker compose config --quiet` to validate the configuration. Starting the service downloads the specified image if it is absent.

## Cleanup

Identify resources by project and service labels or by the IDs recorded when the task created them. Check volume ownership before deleting persisted data. State which containers, networks and volumes a proposed cleanup would affect. Prefer a project-scoped cleanup to an engine-wide prune.

References: [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Compose service configuration](https://docs.docker.com/reference/compose-file/services/).
