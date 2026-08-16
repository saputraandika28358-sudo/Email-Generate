// Local-only email-style identity generator.
// Does not create real accounts or send email.
const crypto = require("crypto");

const MAX_EMAILS = 5;

function makeEmail() {
  return crypto.randomBytes(6).toString("hex") + "@example.local";
}

const count = Math.max(1, Math.min(MAX_EMAILS, Number(process.argv[2] || 1)));

console.log("Generated local identities:");
for (let i = 0; i < count; i++) {
  console.log("- " + makeEmail());
}
console.log("\nThese are simulated/local identities only.");
