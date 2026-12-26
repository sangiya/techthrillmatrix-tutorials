# Setup commands for Windows, macOS and Ubuntu

Copy the line for your computer, paste it in the terminal and press Enter.

- **Windows:** open **PowerShell** from the Start menu. `winget` comes with current Windows 10 and 11.
- **macOS:** open **Terminal**. Install Homebrew first with the command on <https://brew.sh/>.
- **Ubuntu:** press `Ctrl+Alt+T`. Run `sudo apt update` once first. `sudo` asks for your password, and nothing is shown while you type it.

After an install, **open a new terminal** before you check the version.

## Needed for every course

| Tool | Windows | macOS | Ubuntu | Check |
| --- | --- | --- | --- | --- |
| VS Code | `winget install -e --id Microsoft.VisualStudioCode` | `brew install --cask visual-studio-code` | `sudo snap install --classic code` | `code --version` |
| Git | `winget install -e --id Git.Git` | `brew install git` | `sudo apt install git` | `git --version` |

## Languages

| Tool | Windows | macOS | Ubuntu | Check |
| --- | --- | --- | --- | --- |
| Python | `winget install -e 9NQ7512CXL7T` | `brew install python` | `sudo apt install python3 python3-venv` | `python --version` on Windows, `python3 --version` on macOS and Ubuntu |
| Java 25 | `winget install -e --id EclipseAdoptium.Temurin.25.JDK` | `brew install --cask temurin@25` | `sudo apt install openjdk-25-jdk` | `java --version` |
| Node.js | `winget install -e --id OpenJS.NodeJS.LTS` | `brew install node` | `sudo snap install node --classic` | `node --version` |
| PostgreSQL | `winget install -e --id PostgreSQL.PostgreSQL.18` | `brew install postgresql@18` | `sudo apt install postgresql` | `psql --version` |

Ubuntu can give an older PostgreSQL version than Windows and macOS. That is fine for this course.

## VS Code extensions

These two are the same on every computer:

```bash
code --install-extension ms-python.python
code --install-extension vscjava.vscode-java-pack
```

## Tools for other courses

| Tool | Windows | macOS | Ubuntu | Check |
| --- | --- | --- | --- | --- |
| IntelliJ IDEA | `winget install -e --id JetBrains.IntelliJIDEA` | `brew install --cask intellij-idea` | [Download page](https://www.jetbrains.com/idea/download/) | Open it |
| Maven | [Install page](https://maven.apache.org/install.html) | `brew install maven` | `sudo apt install maven` | `mvn --version` |
| DBeaver | `winget install -e --id DBeaver.DBeaver.Community` | `brew install --cask dbeaver-community` | [Download page](https://dbeaver.io/download/) | Open it |
| Docker | `winget install -e --id Docker.DockerDesktop` | `brew install --cask docker-desktop` | `sudo apt install docker.io docker-compose-v2` | `docker --version` |
| kubectl | `winget install -e --id Kubernetes.kubectl` | `brew install kubernetes-cli` | `sudo snap install kubectl --classic` | `kubectl version --client` |
| kind | `winget install -e --id Kubernetes.kind` | `brew install kind` | [Install page](https://kind.sigs.k8s.io/docs/user/quick-start/#installation) | `kind version` |
| Helm | `winget install -e --id Helm.Helm` | `brew install helm` | [Install page](https://helm.sh/docs/intro/install/) | `helm version` |
| AWS CLI | `winget install -e --id Amazon.AWSCLI` | `brew install awscli` | [Install page](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) | `aws --version` |
| Tesseract | `winget install -e --id tesseract-ocr.tesseract` | `brew install tesseract` | `sudo apt install tesseract-ocr` | `tesseract --version` |
| Wireshark | `winget install -e --id WiresharkFoundation.Wireshark` | `brew install --cask wireshark-app` | `sudo apt install wireshark` | Open it |

## If a command does not work

- **"not recognized" or "command not found" after an install:** open a new terminal. If it still fails, restart the computer.
- **`winget` is missing:** install **App Installer** from the Microsoft Store.
- **A work or school computer blocks installs:** ask the person who manages it.

Package names were checked on 26 December 2026. Commands were not run on every system.
