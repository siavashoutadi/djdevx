# djdevx

**Usage**:

```console
$ djdevx [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--install-completion`: Install completion for the current shell.
* `--show-completion`: Show completion for the current shell, to copy it or customize the installation.
* `--help`: Show this message and exit.

**Commands**:

* `version`: Show the application version
* `requirement`: Check and install system requirements
* `new`: Create a new project
* `profiles`: Create and manage project profiles
* `packages`: Manage Django packages
* `frameworks`: Manage CSS/JS frameworks
* `features`: Manage features
* `create`: Create new Django applications
* `database`: Manage database infrastructure
* `cache`: Manage cache infrastructure
* `task-queue`: Manage task queue infrastructure
* `scheduler`: Manage schedulers
* `settings`: Manage project secrets and configs
* `dev`: Manage the local development environment
* `skill`: Install AI agent skills
* `deployment`: Generate deployment manifests

## djdevx version

Show the application version

**Usage**:

```console
$ djdevx version [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

## djdevx requirement

Check and install system requirements

**Usage**:

```console
$ djdevx requirement [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `verify`: Check the requirements for project creation.
* `install`: Install the required tools for project...

## djdevx requirement verify

Check the requirements for project creation.

**Usage**:

```console
$ djdevx requirement verify [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx requirement install

Install the required tools for project creation.

**Usage**:

```console
$ djdevx requirement install [OPTIONS]
```

**Options**:

* `-t, --tool <str>`: Tool to install (pixi, git, docker). If omitted, prompts.
* `--dry-run`: Print commands without running them.
* `-v, --verbose`: Print each command before running it.
* `--help`: Show this message and exit.

## djdevx new

Create a new project

**Usage**:

```console
$ djdevx new [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--project-name <str>`: The name of the project
* `--project-description <str>`: The description of the project
* `--project-directory <path>`: The directory to initialize the project in
* `--python-version <str>`: The minimum python version for the project
* `--git-init / --no-git-init`: whether to initialize a git repository in the project directory  [default: git-init]
* `--profile <str>`: Path, URL, or name of a profile to install
* `--answers <str>`: Path or URL to an answers file for install parameters
* `-v, --verbose`: Show full output of all commands
* `--help`: Show this message and exit.

## djdevx profiles

Create and manage project profiles

**Usage**:

```console
$ djdevx profiles [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `create`: Create a project profile interactively or...
* `list`: List available built-in profiles.

## djdevx profiles create

Create a project profile interactively or from the current project.

**Usage**:

```console
$ djdevx profiles create [OPTIONS]
```

**Options**:

* `-o, --output <path>`: Output file path for the profile (default: ddx-profile.toml)
* `--from-project`: Generate the profile from the current project instead of prompting
* `--interactive`: Build the profile interactively instead of prompting
* `--help`: Show this message and exit.

## djdevx profiles list

List available built-in profiles.

**Usage**:

```console
$ djdevx profiles list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx packages

Manage Django packages

**Usage**:

```console
$ djdevx packages [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx packages list

List all available providers in a table.

**Usage**:

```console
$ djdevx packages list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx packages add

Install a provider.

**Usage**:

```console
$ djdevx packages add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Package name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx packages remove

Remove a provider.

**Usage**:

```console
$ djdevx packages remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Package name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx frameworks

Manage CSS/JS frameworks

**Usage**:

```console
$ djdevx frameworks [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx frameworks list

List all available providers in a table.

**Usage**:

```console
$ djdevx frameworks list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx frameworks add

Install a provider.

**Usage**:

```console
$ djdevx frameworks add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Framework name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx frameworks remove

Remove a provider.

**Usage**:

```console
$ djdevx frameworks remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Framework name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx features

Manage features

**Usage**:

```console
$ djdevx features [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx features list

List all available providers in a table.

**Usage**:

```console
$ djdevx features list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx features add

Install a provider.

**Usage**:

```console
$ djdevx features add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Feature name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx features remove

Remove a provider.

**Usage**:

```console
$ djdevx features remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Feature name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx create

Create new Django applications

**Usage**:

```console
$ djdevx create [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `app`: Create a new Django application.
* `base-model`: Create a timestamped abstract base model.
* `factory-boy`: Generate a factory-boy factory for one or...
* `seed-command`: Generate a management command that seeds...

## djdevx create app

Create a new Django application.

**Usage**:

```console
$ djdevx create app [OPTIONS]
```

**Options**:

* `--name <str>`: Application name
* `--help`: Show this message and exit.

## djdevx create base-model

Create a timestamped abstract base model.

**Usage**:

```console
$ djdevx create base-model [OPTIONS]
```

**Options**:

* `--app <str>`: Target Django app name  [default: core]
* `--class-name <str>`: Abstract base model class name  [default: TimeStampedModel]
* `--help`: Show this message and exit.

## djdevx create factory-boy

Generate a factory-boy factory for one or more project models.

Re-running the command refreshes existing factories with any fields the
models gained since the last run (new fields, many-to-many hooks, unique
attributes), preserving manual edits.

**Usage**:

```console
$ djdevx create factory-boy [OPTIONS]
```

**Options**:

* `--model <list[str]>`: Model (app_label.ModelName) to generate a factory boy factory for
* `--help`: Show this message and exit.

## djdevx create seed-command

Generate a management command that seeds project models via factory-boy.

Writes a ``management/commands/app.py`` module per app for the chosen
models, each exposing a ``seed_all`` subcommand that runs every per-model
seed, a ``clean_all`` subcommand that runs every per-model clean, plus one
seed and clean subcommand per model (suffixed with the lowercased model
name) backed by the app factories. Factory-boy factories are generated first when
missing, so the seed command and the factories stay connected.

**Usage**:

```console
$ djdevx create seed-command [OPTIONS]
```

**Options**:

* `--model <list[str]>`: Model (app_label.ModelName) to generate a seed management command for
* `--help`: Show this message and exit.

## djdevx database

Manage database infrastructure

**Usage**:

```console
$ djdevx database [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx database list

List all available providers in a table.

**Usage**:

```console
$ djdevx database list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx database add

Install a provider.

**Usage**:

```console
$ djdevx database add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Database name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx database remove

Remove a provider.

**Usage**:

```console
$ djdevx database remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Database name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx cache

Manage cache infrastructure

**Usage**:

```console
$ djdevx cache [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx cache list

List all available providers in a table.

**Usage**:

```console
$ djdevx cache list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx cache add

Install a provider.

**Usage**:

```console
$ djdevx cache add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Cache name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx cache remove

Remove a provider.

**Usage**:

```console
$ djdevx cache remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Cache name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx task-queue

Manage task queue infrastructure

**Usage**:

```console
$ djdevx task-queue [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx task-queue list

List all available providers in a table.

**Usage**:

```console
$ djdevx task-queue list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx task-queue add

Install a provider.

**Usage**:

```console
$ djdevx task-queue add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Task queue name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx task-queue remove

Remove a provider.

**Usage**:

```console
$ djdevx task-queue remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Task queue name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx scheduler

Manage schedulers

**Usage**:

```console
$ djdevx scheduler [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx scheduler list

List all available providers in a table.

**Usage**:

```console
$ djdevx scheduler list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx scheduler add

Install a provider.

**Usage**:

```console
$ djdevx scheduler add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Scheduler name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx scheduler remove

Remove a provider.

**Usage**:

```console
$ djdevx scheduler remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Scheduler name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx settings

Manage project secrets and configs

**Usage**:

```console
$ djdevx settings [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `secrets`: Manage project secrets
* `configs`: Manage project config variables

## djdevx settings secrets

Manage project secrets

**Usage**:

```console
$ djdevx settings secrets [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List secrets for the given environment.
* `init`: Initialize secrets for the given environment.
* `verify`: Verify secrets completeness.

## djdevx settings secrets list

List secrets for the given environment.

**Usage**:

```console
$ djdevx settings secrets list [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx settings secrets init

Initialize secrets for the given environment.

**Usage**:

```console
$ djdevx settings secrets init [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx settings secrets verify

Verify secrets completeness.

**Usage**:

```console
$ djdevx settings secrets verify [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx settings configs

Manage project config variables

**Usage**:

```console
$ djdevx settings configs [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List config vars for the given environment.
* `init`: Initialize config vars for the given...
* `verify`: Verify config vars completeness.

## djdevx settings configs list

List config vars for the given environment.

**Usage**:

```console
$ djdevx settings configs list [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx settings configs init

Initialize config vars for the given environment.

**Usage**:

```console
$ djdevx settings configs init [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx settings configs verify

Verify config vars completeness.

**Usage**:

```console
$ djdevx settings configs verify [OPTIONS] {env}
```

**Arguments**:

* `env <dev|prod>`: Environment: dev or prod  [required]

**Options**:

* `--help`: Show this message and exit.

## djdevx dev

Manage the local development environment

**Usage**:

```console
$ djdevx dev [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `start`: Start the local dev environment...
* `runserver`: Run the dev server (tailwind-aware).
* `up`: Start installed...
* `down`: Stop installed...
* `status`: Show service up/down, migrate state, and...
* `credentials`: Show how to connect to each installed dev...
* `database`: Manage the local dev database
* `cache`: Manage the local dev cache
* `otel`: Manage the local dev OTel stack
* `task-queue`: Manage the local dev task queue
* `scheduler`: Manage the local dev scheduler

## djdevx dev start

Start the local dev environment (idempotent) and run the dev server.

Any additional arguments are forwarded to the dev server command.

**Usage**:

```console
$ djdevx dev start [OPTIONS]
```

**Options**:

* `--skip-settings`: Skip settings configs/secrets init
* `--skip-migrate`: Skip database migrations
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx dev runserver

Run the dev server (tailwind-aware).

Any additional arguments (including ``--help``) are forwarded to the
underlying Django ``runserver`` command.

**Usage**:

```console
$ djdevx dev runserver [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev up

Start installed database/cache/otel/task-queue/scheduler services (pixi-native, idempotent).

**Usage**:

```console
$ djdevx dev up [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev down

Stop installed database/cache/otel/task-queue/scheduler services.

**Usage**:

```console
$ djdevx dev down [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev status

Show service up/down, migrate state, and settings state.

**Usage**:

```console
$ djdevx dev status [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev credentials

Show how to connect to each installed dev service (host/port/credentials).

**Usage**:

```console
$ djdevx dev credentials [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev database

Manage the local dev database

**Usage**:

```console
$ djdevx dev database [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `init`: Start the dev database and apply pending...
* `reset`: Flush all data, keeping the service running.
* `purge`: Stop the service and delete its data under...

## djdevx dev database init

Start the dev database and apply pending migrations.

**Usage**:

```console
$ djdevx dev database init [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev database reset

Flush all data, keeping the service running.

**Usage**:

```console
$ djdevx dev database reset [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev database purge

Stop the service and delete its data under .pixi/devdata/.

**Usage**:

```console
$ djdevx dev database purge [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev cache

Manage the local dev cache

**Usage**:

```console
$ djdevx dev cache [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `init`: Start the dev cache.
* `reset`: Flush all data, keeping the service running.
* `purge`: Stop the service and delete its data under...

## djdevx dev cache init

Start the dev cache.

**Usage**:

```console
$ djdevx dev cache init [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev cache reset

Flush all data, keeping the service running.

**Usage**:

```console
$ djdevx dev cache reset [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev cache purge

Stop the service and delete its data under .pixi/devdata/.

**Usage**:

```console
$ djdevx dev cache purge [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev otel

Manage the local dev OTel stack

**Usage**:

```console
$ djdevx dev otel [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `init`: Start the otel collector and OpenObserve.
* `reset`: Flush telemetry data, keeping the services...
* `purge`: Stop the services and delete their data...

## djdevx dev otel init

Start the otel collector and OpenObserve.

**Usage**:

```console
$ djdevx dev otel init [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev otel reset

Flush telemetry data, keeping the services running.

**Usage**:

```console
$ djdevx dev otel reset [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev otel purge

Stop the services and delete their data under .pixi/devdata/.

**Usage**:

```console
$ djdevx dev otel purge [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev task-queue

Manage the local dev task queue

**Usage**:

```console
$ djdevx dev task-queue [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `init`: Start the Celery worker daemon.
* `reset`: Restart the Celery worker (tasks have no...
* `purge`: Stop the worker and remove its state under...

## djdevx dev task-queue init

Start the Celery worker daemon.

**Usage**:

```console
$ djdevx dev task-queue init [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev task-queue reset

Restart the Celery worker (tasks have no queue-backed data to flush).

**Usage**:

```console
$ djdevx dev task-queue reset [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev task-queue purge

Stop the worker and remove its state under .pixi/devdata/.

**Usage**:

```console
$ djdevx dev task-queue purge [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev scheduler

Manage the local dev scheduler

**Usage**:

```console
$ djdevx dev scheduler [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `init`: Start the Celery Beat daemon.
* `reset`: Restart Celery Beat (periodic task...
* `purge`: Stop Beat and remove its state under...

## djdevx dev scheduler init

Start the Celery Beat daemon.

**Usage**:

```console
$ djdevx dev scheduler init [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev scheduler reset

Restart Celery Beat (periodic task definitions live in the database).

**Usage**:

```console
$ djdevx dev scheduler reset [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx dev scheduler purge

Stop Beat and remove its state under .pixi/devdata/.

**Usage**:

```console
$ djdevx dev scheduler purge [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx skill

Install AI agent skills

**Usage**:

```console
$ djdevx skill [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List all available providers in a table.
* `add`: Install a provider.
* `remove`: Remove a provider.

## djdevx skill list

List all available providers in a table.

**Usage**:

```console
$ djdevx skill list [OPTIONS]
```

**Options**:

* `--help`: Show this message and exit.

## djdevx skill add

Install a provider.

**Usage**:

```console
$ djdevx skill add [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Skill name to install

**Options**:

* `-p, --provider <str>`: Variant/provider name
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx skill remove

Remove a provider.

**Usage**:

```console
$ djdevx skill remove [OPTIONS] [name]
```

**Arguments**:

* `name <str>`: Skill name to remove

**Options**:

* `-p, --provider <str>`: Variant/provider to remove
* `-v, --verbose`: Show full pixi output
* `--help`: Show this message and exit.

## djdevx deployment

Generate deployment manifests

**Usage**:

```console
$ djdevx deployment [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `docker-compose`: Docker Compose: generate manifests + verify

## djdevx deployment docker-compose

Docker Compose: generate manifests + verify

**Usage**:

```console
$ djdevx deployment docker-compose [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `generate`
* `verify`

## djdevx deployment docker-compose generate

**Usage**:

```console
$ djdevx deployment docker-compose generate [OPTIONS]
```

**Options**:

* `-o, --output <path>`: Output directory for manifests
* `--domain <str>`: Domain name for the deployment
* `--traefik-email <str>`: Email for Let&#x27;s Encrypt certificates
* `--cloudflare-token <str>`: CF_DNS_API_TOKEN for Cloudflare DNS challenge (optional)
* `--help`: Show this message and exit.

## djdevx deployment docker-compose verify

**Usage**:

```console
$ djdevx deployment docker-compose verify [OPTIONS]
```

**Options**:

* `-o, --output <path>`: Output directory for manifests
* `--help`: Show this message and exit.
