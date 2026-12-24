/* Chapter 1, fig:gop-bisect. Bisection in a history of commits. The sliders set the number of commits n, the first
   bad commit b and the number of runs done. Commit 1 passes and commit n fails, so the N = n - 1 commits 2 to n can
   be the first bad one, as in ex:gop-bisect. Each run tests the middle commit of those still in doubt, rounding
   down, m = floor((lo + hi - 1)/2) for the range lo to hi: a commit at or after b fails and the range becomes lo to
   m, a commit before b passes and it becomes m + 1 to hi. Each row is one run: the bar is the range before the run
   and the dot the commit tested, open if it passed and filled if it failed. The last bar, in the accent colour, is
   the range after the runs done. The commit axis runs from 0 to n + 1, so no bar or mark sits on the edge of the
   panel. */
phbFigure("gop-bisect", (function () {
  var W = 400, H = 300, XL = 30, XR = 350, YT = 44, DY = 16, YB = 192;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function dot(x, y, open) {
    if (open) {
      return '<circle class="bg" cx="' + f(x) + '" cy="' + f(y) + '" r="3.4"/>' +
        '<circle class="line" cx="' + f(x) + '" cy="' + f(y) + '" r="3.4"/>';
    }
    return '<circle class="dot" cx="' + f(x) + '" cy="' + f(y) + '" r="3.4"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  // the runs of the search: the range before each run, the commit tested and its verdict
  function search(n, b) {
    var lo = 2, hi = n, runs = [], m, bad;
    while (lo < hi) {
      m = Math.floor((lo + hi - 1) / 2);
      bad = m >= b;
      runs.push({ lo: lo, hi: hi, m: m, bad: bad });
      if (bad) hi = m; else lo = m + 1;
    }
    return runs;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = clamp(Math.round(v.n), 10, 200), b = clamp(Math.round(v.b), 2, n), k = clamp(Math.round(v.k), 0, 8);
      var runs = search(n, b), done = Math.min(k, runs.length), w = 0, lo, hi;
      while (Math.pow(2, w) < n - 1) w++;
      if (done < runs.length) { lo = runs[done].lo; hi = runs[done].hi; } else { lo = b; hi = b; }
      return { n: n, b: b, done: done, runs: runs, lo: lo, hi: hi, doubt: hi - lo + 1, total: runs.length, worst: w,
        next: done < runs.length ? runs[done].m : 0, say: done < runs.length ? "searching" : "found" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, r, y, p, s;
      var ts = m.n <= 20 ? 2 : m.n <= 50 ? 10 : m.n <= 120 ? 25 : 50;
      function X(c) { return XL + c / (m.n + 1) * (XR - XL); }
      function bar(lo, hi, y, c) {
        return '<rect class="' + (c || "soft") + '" x="' + f(X(lo - 0.5)) + '" y="' + f(y - 4) + '" width="' +
          f(X(hi + 0.5) - X(lo - 0.5)) + '" height="8"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Chia đôi lịch sử: mỗi lần chạy kiểm thử commit ở giữa" :
        "Bisection: each run tests the middle commit", "start"));
      out.push(ln("alt", X(m.b), YT - 10, X(m.b), YB));
      out.push(tx("num", X(m.b), YT - 14, it("b") + " = " + t.num(m.b, 0)));
      for (i = 0; i < m.done; i++) {
        r = m.runs[i]; y = YT + i * DY;
        out.push(bar(r.lo, r.hi, y), dot(X(r.m), y, !r.bad));
      }
      y = YT + m.done * DY;
      out.push(bar(m.lo, m.hi, y, "fill-a"));
      out.push(ln("axis", XL, YB, XR, YB));
      for (p = 0; p <= m.n; p += ts) {
        s = p === 0 ? 1 : p;
        out.push(ln("tick", X(s), YB, X(s), YB + 4), tx("num", X(s), YB + 15, t.num(s, 0)));
      }
      if (m.n % ts !== 0) out.push(ln("tick", X(m.n), YB, X(m.n), YB + 4), tx("num", X(m.n), YB + 15, t.num(m.n, 0)));
      out.push(tx("lab", XR + 4, YB + 4, "commit", "start"));
      out.push(dot(40, 226, true), tx("num", 47, 230, vi ? "đạt" : "passed", "start"));
      out.push(dot(130, 226, false), tx("num", 137, 230, vi ? "không đạt" : "failed", "start"));
      out.push('<rect class="fill-a" x="214" y="222" width="18" height="8"/>',
        tx("num", 238, 230, vi ? "còn nghi ngờ sau các lần chạy" : "in doubt after the runs", "start"));
      out.push(tx("num", 8, 248, t.num(m.n, 0) + (vi ? " commit; sau " : " commits; after ") +
        t.num(m.done, 0) + (vi ? " lần chạy, còn " : (m.done === 1 ? " run, " : " runs, ")) + t.num(m.doubt, 0) +
        (vi ? " commit nghi ngờ: " : " in doubt: ") + t.num(m.lo, 0) + (vi ? " đến " : " to ") + t.num(m.hi, 0),
        "start"));
      out.push(tx("num", 8, 266, m.next ? (vi ? "Lần chạy sau thử commit " : "The next run tests commit ") +
        t.num(m.next, 0) : (vi ? "Đã tìm thấy commit hỏng đầu tiên: " : "First bad commit found: ") +
        t.num(m.b, 0), "start"));
      out.push(tx("num", 8, 284, (vi ? "Lần tìm này cần " : "This search needs ") + t.num(m.total, 0) +
        (vi ? " lần chạy; nhiều nhất ⌈log" : " runs; at most ⌈log") + '<tspan class="sub" dy="3">2</tspan>' +
        '<tspan dy="-3"> ' + it("N") + "⌉ = " + t.num(m.worst, 0) + (vi ? " với " : " for ") + it("N") +
        " = " + t.num(m.n - 1, 0) + "</tspan>", "start"));
      return out.join("");
    },
  };
})());
