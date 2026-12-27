(() => {
  "use strict";
  const find = selector => document.querySelector(selector);
  const input = find("#query");
  const clear = find("#clear");
  const shortcuts = find("kbd");
  const buttons = Array.from(document.querySelectorAll(".filters button"));
  const clean = text => text.normalize("NFKC").toLowerCase().replace(/\s+/g, "");
  const entries = Array.from(document.querySelectorAll("details"), item => ({
    item, words: clean(item.textContent + " " + item.dataset.terms)
  }));
  let topic = "all";
  function filter() {
    const parts = input.value.trim().split(/\s+/).map(clean);
    const typing = !!input.value;
    shortcuts.hidden = typing;
    clear.hidden = !typing;
    buttons.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.topic === topic)));
    let count = 0;
    for (const { item, words } of entries) {
      item.hidden = (topic !== "all" && item.dataset.topic !== topic) || !parts.every(word => words.includes(word));
      if (!item.hidden) count++;
    }
    find("#empty").hidden = count > 0;
    find("#status").textContent = count ? "找到 " + count + " 个问题" : "没有匹配的问题";
  }
  for (const button of buttons) {
    button.addEventListener("click", () => {
      topic = button.dataset.topic;
      filter();
    });
  }
  input.addEventListener("input", () => {
    topic = "all";
    filter();
  });
  function reset() {
    input.value = "";
    topic = "all";
    filter();
    input.focus();
  }
  clear.addEventListener("click", reset);
  find("#reset").addEventListener("click", reset);
  document.addEventListener("keydown", event => {
    if (event.isComposing || event.altKey || event.metaKey || event.ctrlKey) return;
    if (event.key === "/" && event.target !== input) {
      event.preventDefault();
      input.focus();
    } else if (event.key === "Escape" && event.target === input) reset();
  });
  find(".search").hidden = find(".filters").hidden = false;
  filter();
  const copy = find("#copy-mail");
  const message = find("#copied");
  if (navigator.clipboard && navigator.clipboard.writeText) {
    copy.hidden = false;
    let timer;
    copy.addEventListener("click", async () => {
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(find(".address a").textContent.trim());
        message.textContent = "邮箱地址已复制";
      } catch {
        message.textContent = "请长按或选中邮箱地址进行复制";
      }
      timer = setTimeout(() => { message.textContent = ""; }, 3600);
    });
  }
})();
