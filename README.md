# RISC-V RV32I CPU

A WIP 5-stage pipelined RISC-V (`RV32I + Zicsr + Zifencei`) processor in SystemVerilog.

## Getting Started

1. **Prepare Docker & VS Code:**
   - Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and wait for the engine to start.
   - Install [VS Code](https://code.visualstudio.com/) and the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers).
2. **Open in Container:**
   - Open this repository in VS Code and run **Dev Containers: Reopen in Container**.
   - The container includes **Verilator**, **Verible**, **RISC-V GCC (`riscv64-unknown-elf-gcc`)**, **Yosys**, **cocotb**, **Surfer**, and **TerosHDL**.
3. **Verify:**
   - Run `make` in the container terminal to see available workflows, or `make check` to run all checks.

### TerosHDL project

1. Select the TerosHDL icon in the VS Code Activity Bar.
2. Under **Projects**, select **Add Project** -> **Load project from YAML EDAM**.
3. Select `edam.yml` from the repository root and set `riscv_rv32i_cpu` as the active project.

## `make` workflows

| Command | Behavior |
| --- | --- |
| `make` | Show help message. |
| `make edam` | Refresh the TerosHDL source list from `rtl/`. |
| `make format` | Format Python and HDL code. |
| `make check` | Run full lint, format check, and all tests. |
| `make test` | Run software and tooling tests (`tests/`). |
| `make tb` | Run hardware simulation testbenches (`tb/`). |
| `make waves` | Run testbenches and record VCD waveforms. |

## Repository structure

```text
.devcontainer/       Required toolchain (Verilator, Verible, RISC-V GCC, TerosHDL)
.github/workflows/   Container-based CI
.vscode/             Editor settings and extension recommendations
rtl/                 Synthesizable SystemVerilog sources
tb/                  Cocotb hardware simulation testbenches
tests/               Repository and tooling consistency tests
tools/               Shared simulation runner, HDL discovery, and quality workflows
edam.yml             TerosHDL source list and top-level selection
pyproject.toml       Python dependencies and tool configuration
uv.lock              Locked Python environment
Makefile             Local and CI workflows
```
