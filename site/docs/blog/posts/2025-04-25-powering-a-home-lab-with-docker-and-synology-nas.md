---
date: 2025-04-25T09:25:00
authors:
  - markbac
categories:
  - Home lab
slug: powering-a-home-lab-with-docker-and-synology-nas
---

# Powering a Home Lab with Docker

*Part of the [networking and home lab series](2025-04-25-networking-and-home-lab-series.md).*

A home lab is somewhere to run your own services, and to break things without anybody ringing you about it. You don't need much: a NAS, a small PC or a Raspberry Pi will do. **Docker** is what makes it manageable, because each service comes in its own box and can be thrown away and put back.

<!-- more -->

This post covers how Docker works, how to set things up so that you can rebuild them, what's worth running, and how to look after it all.

```mermaid
flowchart LR
    Y[You] --> D[Dashboard]
    D --> A[Apps you use]
    D --> M[Monitoring]
    M -->|checks| A
    M -->|tells you| Y
    A --> S[(Your data)]
    S --> B[(Backup, somewhere else)]
```

## Docker in five minutes

| Word | What it means |
| --- | --- |
| **Image** | The packaged software. You download it, and it never changes |
| **Container** | A running copy of an image. You can delete it and make another |
| **Volume** | A folder that lives outside the container. **Your data goes here** |
| **Compose file** | A text file that says which containers to run, and how |

A virtual machine pretends to be a whole computer. A container shares the machine's own operating system core, so it starts in seconds and uses less memory.

The one rule to remember: **anything inside a container is lost when it's replaced, unless it's in a volume.** Most early disasters come from forgetting that.

## Install it

- **On a Synology NAS**, open Package Centre and install **Container Manager**. It was called Docker before DSM 7.2. Not every model supports it.
- **On Linux or a Raspberry Pi**, follow [Docker's own instructions](https://docs.docker.com/engine/install/). The version in your system's package list may be an old one.

## Write it down as you go

You can start a container by typing a long command, but in six months you won't remember what you typed. Use a Compose file from the first day:

```yaml
# /opt/stacks/uptime-kuma/compose.yaml
services:
  uptime-kuma:
    image: louislam/uptime-kuma:2
    restart: unless-stopped
    ports:
      - "3001:3001"
    volumes:
      - ./data:/app/data
```

Then, in that folder:

```sh
docker compose up -d
```

In `"3001:3001"`, the first number is the port on your machine and the second is the port inside the container. Only the first is yours to change. If two services want the same one, give one of them a different first number.

Keep one folder for each service, and keep the Compose files in Git. If the machine dies, those files and a backup of your data are all you need to start again. Leave passwords out of Git: put them in a separate `.env` file, and list that file in `.gitignore`.

## What's worth running

Start with one thing that you'd really use. These are common choices, with the port that each uses inside its container.

| For | Try | Port |
| --- | --- | ---: |
| **Managing containers** | [Portainer](https://github.com/portainer/portainer) | 9443 |
| **A front page for everything** | [Homepage](https://github.com/gethomepage/homepage) | 3000 |
| | [Homarr](https://github.com/homarr-labs/homarr) | 7575 |
| | [Heimdall](https://github.com/linuxserver/Heimdall) | 80 |
| | [Flame](https://github.com/pawelmalak/flame) | 5005 |
| **Is it up?** | [Uptime Kuma](https://github.com/louislam/uptime-kuma) | 3001 |
| **How busy is the machine?** | [Glances](https://github.com/nicolargo/glances) | 61208 |
| **How busy is each container?** | [cAdvisor](https://github.com/google/cadvisor) | 8080 |
| **How fast is my internet?** | [Speedtest Tracker](https://github.com/alexjustesen/speedtest-tracker) | 80 |
| **Controlling the house** | [Home Assistant](https://www.home-assistant.io/) | 8123 |
| **Joining things together** | [Node-RED](https://nodered.org/) | 1880 |
| **Writing code in a browser** | [code-server](https://github.com/coder/code-server) | 8080 |
| **Notes and guides** | [Wiki.js](https://js.wiki/) (needs a database too) | 3000 |
| **Quick drawings** | [Excalidraw](https://github.com/excalidraw/excalidraw) | 80 |

Read each project's own setup page before you start it. Some need one more setting, such as a secret key or the address you'll visit it on, and won't start without it.

### Choosing a dashboard

All four do the main job, which is a page of links to your services.

- **Heimdall** is the simplest. You add tiles by clicking.
- **Homarr** is set up in the browser too, by dragging things around, and can show live information.
- **Homepage** is set up in text files, so it can live in Git with everything else.
- **Flame** is small and plain.

If other people at home will use it, let them choose.

## Know when something breaks

You don't need a wall of graphs. You need to know when something you care about has stopped, preferably before somebody shouts up the stairs.

1. **List what matters.** It's usually the internet, the DNS server, and two or three services.
2. **Check those from outside themselves.** A monitor on the same machine can't tell you that the machine is off.
3. **Send the alert somewhere you'll see it**, such as your phone.
4. **Delete alerts that you ignore.** Ten false alarms teach you to miss the real one.

Add graphs later, when you have a question that needs one. "Why is it slow every evening?" is a good reason. Prometheus, to collect the figures, and Grafana, to draw them, are the usual pair.

## Keeping it up to date

Old software is how most small servers get broken into, so updates matter. They're also how most small servers get broken.

```sh
docker compose pull
docker compose up -d
```

Should that happen by itself? It depends on what you'd lose:

| Kind of service | Suggestion |
| --- | --- |
| Easy to replace, such as a dashboard | Updating automatically is fine |
| Holds your data, such as a wiki or photos | Read the release notes, back up, then update by hand |
| The database under something | Fix the version, such as `postgres:17-alpine`, and move between big versions only by following the instructions |

Avoid the `latest` tag for anything that matters. It means "whatever is newest today", so you can't tell what you were running yesterday.

Many guides recommend **Watchtower** for automatic updates. [Its project is now archived](https://github.com/containrrr/watchtower), so it won't get fixes, and it needs full control of Docker to do its job. I'd choose something that only tells you when there's an update, such as [Diun](https://github.com/crazy-max/diun).

## Staying safe

- **Don't open these services to the internet.** Use a [VPN](2025-04-25-vpns-secure-tunnels-for-remote-access-and-privacy.md) to reach them from outside.
- **Be careful with `/var/run/docker.sock`.** A container that's given this file can control everything on the machine. Portainer needs it. A dashboard probably doesn't.
- **Change the default password** before you do anything else.
- **Back up the volumes**, and keep a copy off the machine. Copying a running database can give you a broken copy, so use the database's own backup command, or stop it first.
- **Try restoring one.** Until you have, you don't know that you have a backup.

## A sensible order

1. One useful service, in a Compose file, in Git.
2. A backup, and a test that it works.
3. Uptime checks, with alerts to your phone.
4. A dashboard, when you have more links than you can remember.
5. Everything else, one at a time.

Most home labs fall over because too much was added at once and none of it was written down. Go slowly, and it will still be running next year.

*Six older posts on running things in Docker at home are now combined in this one.*
