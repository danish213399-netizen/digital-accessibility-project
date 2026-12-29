const form = document.querySelector("#scan-form");
const button = document.querySelector("#scan-button");
const loading = document.querySelector("#loading");
const errorBox = document.querySelector("#error");
const results = document.querySelector("#results");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const url = document.querySelector("#url").value.trim();
  errorBox.hidden = true;
  results.hidden = true;
  loading.hidden = false;
  button.disabled = true;
  try {
    const response = await fetch("/api/scan", {
      method: "POST", headers: {"Content-Type":"application/json"},
      body: JSON.stringify({url})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Scan failed.");
    renderResults(data);
    await loadHistory();
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.hidden = false;
  } finally {
    loading.hidden = true;
    button.disabled = false;
  }
});

function renderResults(data) {
  document.querySelector("#score").textContent = `${data.score}/100`;
  document.querySelector("#grade").textContent = data.grade;
  document.querySelector("#issue-count").textContent =
    data.issues.reduce((sum, issue) => sum + issue.count, 0);
  document.querySelector("#status").textContent = data.status_code;
  document.querySelector("#scanned-url").textContent = data.url;
  document.querySelector("#download").href = `/api/report/${data.scan_id}.csv`;

  const issueRoot = document.querySelector("#issues");
  issueRoot.replaceChildren();
  if (!data.issues.length) {
    const p = document.createElement("p");
    p.className = "muted";
    p.textContent = "No issues were detected by the current static checks. Manual testing is still required.";
    issueRoot.append(p);
  }
  data.issues.forEach(issue => {
    const article = document.createElement("article");
    article.className = "issue";
    const head = document.createElement("div");
    head.className = "issue-head";
    const badge = document.createElement("span");
    badge.className = `severity ${issue.severity}`;
    badge.textContent = issue.severity;
    const title = document.createElement("h3");
    title.textContent = `${issue.rule} (${issue.count})`;
    head.append(badge, title);
    const description = document.createElement("p");
    description.textContent = issue.description;
    const recommendation = document.createElement("p");
    recommendation.className = "recommend";
    recommendation.textContent = `Recommendation: ${issue.recommendation}`;
    article.append(head, description, recommendation);
    issueRoot.append(article);
  });

  const list = document.querySelector("#limitations");
  list.replaceChildren();
  data.limitations.forEach(item => {
    const li = document.createElement("li");
    li.textContent = item;
    list.append(li);
  });
  results.hidden = false;
  results.scrollIntoView({behavior:"smooth", block:"start"});
}

async function loadHistory() {
  const root = document.querySelector("#history");
  try {
    const response = await fetch("/api/history");
    const entries = await response.json();
    root.replaceChildren();
    if (!entries.length) {
      root.textContent = "No scans yet.";
      return;
    }
    entries.forEach(item => {
      const row = document.createElement("div");
      row.className = "history-row";
      const left = document.createElement("span");
      left.textContent = item.url;
      const right = document.createElement("strong");
      right.textContent = `${item.score}/100 · ${item.issue_count} issues`;
      row.append(left, right);
      root.append(row);
    });
  } catch {
    root.textContent = "Could not load scan history.";
  }
}
document.querySelector("#refresh-history").addEventListener("click", loadHistory);
loadHistory();
