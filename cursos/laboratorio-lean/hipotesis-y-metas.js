const leanPanel = document.getElementById("editor-lean");
const leanFrame = leanPanel.querySelector("iframe");
const singleColumn = window.matchMedia("(max-width: 61.999rem)");
let practiceLoad = 0;

for (const practice of document.querySelectorAll(".lean-practice")) {
  const button = practice.querySelector("button");
  const starterCode = practice.querySelector("pre code").textContent.trimEnd() + "\n";

  button.addEventListener("click", () => {
    const url = new URL(leanFrame.src);
    // Lean Web reads the starter code on page load, not on a hash-only change.
    url.searchParams.set("practice", String(++practiceLoad));
    url.hash = "code=" + encodeURIComponent(starterCode);
    leanFrame.src = url.href;

    if (singleColumn.matches) {
      leanPanel.focus({ preventScroll: true });
      leanPanel.scrollIntoView({ block: "start" });
    }
  });
}
