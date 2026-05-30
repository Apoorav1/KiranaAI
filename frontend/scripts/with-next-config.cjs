const fs = require("fs");
const path = require("path");
const { spawn } = require("child_process");

const root = path.resolve(__dirname, "..");
const tsConfig = path.join(root, "next.config.ts");
const hiddenTsConfig = path.join(root, "next.config.ts.disabled");

function restoreConfig() {
  if (fs.existsSync(hiddenTsConfig) && !fs.existsSync(tsConfig)) {
    fs.renameSync(hiddenTsConfig, tsConfig);
  }
}

try {
  if (fs.existsSync(tsConfig)) {
    restoreConfig();
    fs.renameSync(tsConfig, hiddenTsConfig);
  }

  const nextBin = require.resolve("next/dist/bin/next", { paths: [root] });
  const child = spawn(process.execPath, [nextBin, ...process.argv.slice(2)], {
    cwd: root,
    stdio: "inherit"
  });

  const stop = (signal) => {
    child.kill(signal);
  };

  process.on("SIGINT", () => stop("SIGINT"));
  process.on("SIGTERM", () => stop("SIGTERM"));

  child.on("exit", (code) => {
    restoreConfig();
    process.exit(code ?? 0);
  });

  child.on("error", (error) => {
    restoreConfig();
    throw error;
  });
} catch (error) {
  restoreConfig();
  throw error;
}
