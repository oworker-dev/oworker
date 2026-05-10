#!/usr/bin/env node

const version = "0.1.0";

const help = `OWorker CLI ${version}

Usage:
  oworker --version
  oworker --help

OWorker CLI is the command-line entrypoint for the OWorker remote delivery network.
`;

const arg = process.argv[2];

if (arg === "--version" || arg === "-v") {
  console.log(version);
} else {
  console.log(help.trimEnd());
}

