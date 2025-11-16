
from google.adk.runtime import LocalRuntime

from pipelineguard.agent import root_agent


def main() -> None:
    runtime = LocalRuntime(agents=[root_agent])
    runtime.run_cli()


if __name__ == "__main__":
    main()
