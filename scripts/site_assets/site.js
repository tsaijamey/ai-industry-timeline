/* Client-side search and filtering for the AI Industry Timeline static portal.
   The pure filter functions are exported for Node.js verification tests. */
(function (global) {
  "use strict";

  var PAGE_SIZE = 60;

  function normalize(value) {
    return String(value == null ? "" : value).toLowerCase();
  }

  function matchesQuery(event, query) {
    var terms = normalize(query).split(/\s+/).filter(Boolean);
    if (!terms.length) return true;
    var haystack = normalize(
      [event.i, event.h, event.e, event.s, event.d].join(" ")
    );
    for (var k = 0; k < terms.length; k++) {
      if (haystack.indexOf(terms[k]) === -1) return false;
    }
    return true;
  }

  function matchesEntity(event, entity) {
    if (!entity) return true;
    var haystack = (event.e || "") + " " + (event.h || "");
    var escaped = entity.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    return new RegExp("\\b" + escaped + "\\b", "i").test(haystack);
  }

  function filterEvents(events, filters) {
    filters = filters || {};
    var query = filters.query || "";
    var month = filters.month || "";
    var category = filters.category || "";
    var entity = filters.entity || "";
    return events.filter(function (ev) {
      if (month && ev.ym !== month) return false;
      if (category && ev.c !== category) return false;
      if (!matchesQuery(ev, query)) return false;
      if (!matchesEntity(ev, entity)) return false;
      return true;
    });
  }

  function initPortal() {
    var dataNode = document.getElementById("event-data");
    var resultsNode = document.getElementById("results");
    if (!dataNode || !resultsNode) return;

    var events = JSON.parse(dataNode.textContent || "[]");
    var state = { query: "", month: "", category: "", entity: "" };
    var matched = events;
    var shown = PAGE_SIZE;

    var qInput = document.getElementById("search-input");
    var monthSelect = document.getElementById("filter-month");
    var countNode = document.getElementById("result-count");
    var moreButton = document.getElementById("load-more");
    var emptyNode = document.getElementById("empty-state");
    var resetButton = document.getElementById("reset-filters");
    var categoryButtons = Array.prototype.slice.call(
      document.querySelectorAll("[data-filter-category]")
    );
    var entityButtons = Array.prototype.slice.call(
      document.querySelectorAll("[data-filter-entity]")
    );

    function readUrlState() {
      if (!global.location || !global.URLSearchParams) return;
      var params = new URLSearchParams(global.location.search || "");
      state.query = params.get("q") || "";
      state.month = params.get("month") || "";
      state.category = params.get("cat") || "";
      state.entity = params.get("entity") || "";
    }

    function writeUrlState() {
      if (!global.history || !global.history.replaceState) return;
      var params = new URLSearchParams();
      if (state.query) params.set("q", state.query);
      if (state.month) params.set("month", state.month);
      if (state.category) params.set("cat", state.category);
      if (state.entity) params.set("entity", state.entity);
      var qs = params.toString();
      var url =
        global.location.pathname + (qs ? "?" + qs : "") + global.location.hash;
      global.history.replaceState(null, "", url);
    }

    function el(tag, className, text) {
      var node = document.createElement(tag);
      if (className) node.className = className;
      if (text != null) node.textContent = text;
      return node;
    }

    function makeLink(href, text, external) {
      var a = document.createElement("a");
      a.href = href;
      a.textContent = text;
      if (external) {
        a.target = "_blank";
        a.rel = "noopener noreferrer";
      }
      return a;
    }

    function renderRow(ev) {
      var li = el("li", "result");

      var meta = el("div", "result-meta");
      var date = el("time", "result-date", ev.dd || ev.d);
      if (/^\d{4}-\d{2}-\d{2}$/.test(ev.d)) date.setAttribute("datetime", ev.d);
      meta.appendChild(date);
      meta.appendChild(el("span", "badge badge-" + ev.c.toLowerCase(), ev.c));
      meta.appendChild(el("span", "result-entities", ev.e));
      li.appendChild(meta);

      var title = el("h3", "result-title");
      title.appendChild(makeLink(ev.u, ev.h));
      li.appendChild(title);

      if (ev.s) li.appendChild(el("p", "result-summary", ev.s));

      var links = el("div", "result-links");
      links.appendChild(makeLink(ev.u, "Event page"));
      links.appendChild(el("span", "dot", "·"));
      links.appendChild(makeLink(ev.g, "GitHub source", true));
      if (ev.o) {
        links.appendChild(el("span", "dot", "·"));
        links.appendChild(makeLink(ev.o, "Primary source", true));
      }
      li.appendChild(links);
      return li;
    }

    function syncControls() {
      if (qInput && qInput.value !== state.query) qInput.value = state.query;
      if (monthSelect) monthSelect.value = state.month;
      categoryButtons.forEach(function (btn) {
        btn.setAttribute(
          "aria-pressed",
          String(btn.getAttribute("data-filter-category") === state.category)
        );
      });
      entityButtons.forEach(function (btn) {
        btn.setAttribute(
          "aria-pressed",
          String(btn.getAttribute("data-filter-entity") === state.entity)
        );
      });
    }

    function render() {
      matched = filterEvents(events, state);
      var slice = matched.slice(0, shown);
      resultsNode.textContent = "";
      slice.forEach(function (ev) {
        resultsNode.appendChild(renderRow(ev));
      });
      if (countNode) {
        countNode.textContent =
          matched.length === events.length
            ? "Showing " + slice.length + " of " + events.length + " events"
            : "Showing " +
              slice.length +
              " of " +
              matched.length +
              " matching events (" +
              events.length +
              " total)";
      }
      if (moreButton) moreButton.hidden = slice.length >= matched.length;
      if (emptyNode) emptyNode.hidden = matched.length !== 0;
      if (resetButton) {
        resetButton.hidden = !(
          state.query ||
          state.month ||
          state.category ||
          state.entity
        );
      }
      syncControls();
      writeUrlState();
    }

    function applyAndResetPage() {
      shown = PAGE_SIZE;
      render();
    }

    if (qInput) {
      qInput.addEventListener("input", function () {
        state.query = qInput.value.trim();
        applyAndResetPage();
      });
    }
    if (monthSelect) {
      monthSelect.addEventListener("change", function () {
        state.month = monthSelect.value;
        applyAndResetPage();
      });
    }
    categoryButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var value = btn.getAttribute("data-filter-category");
        state.category = state.category === value ? "" : value;
        applyAndResetPage();
      });
    });
    entityButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var value = btn.getAttribute("data-filter-entity");
        state.entity = state.entity === value ? "" : value;
        applyAndResetPage();
      });
    });
    if (moreButton) {
      moreButton.addEventListener("click", function () {
        shown += PAGE_SIZE;
        render();
      });
    }
    if (resetButton) {
      resetButton.addEventListener("click", function () {
        state = { query: "", month: "", category: "", entity: "" };
        applyAndResetPage();
      });
    }

    readUrlState();
    render();
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", initPortal);
    } else {
      initPortal();
    }
  }

  var api = {
    filterEvents: filterEvents,
    matchesQuery: matchesQuery,
    matchesEntity: matchesEntity,
    PAGE_SIZE: PAGE_SIZE
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  }
  global.TimelineFilter = api;
})(typeof window !== "undefined" ? window : globalThis);
