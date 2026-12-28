/* Q1, chapter 10, fig:stg-filters. Silver atoms leave a filter +z and meet a second filter whose axis makes the
   angle theta2 with z, and, when n = 3, a third filter at theta3. By eq:stg-tilted a filter passes the fraction
   cos^2(phi/2) of the atoms that left the filter before it, where phi is the angle between the two axes; the rest,
   sin^2(phi/2), go into its minus beam. Every filter but the last blocks its minus beam; the last one shows both.
   The width of a beam grows with the fraction it carries. The dial above a box shows its axis, with z up. The start
   values, 90 degrees and 0 degrees with three filters, give panel (c) of the still picture figs/Q1/q1-10-filters.py. */
phbFigure("filter-chain", (function () {
  var W = 420, H = 200, Y = 112, BW = 46, BH = 34, RAD = Math.PI / 180;
  var X = [44, 174, 304];            // the left edges of the three boxes
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, w) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (w ? ' style="stroke-width:' + f(w) + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 7, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function width(p) { return 0.6 + 4.4 * p; }      // the stroke width of a beam that carries the fraction p
  function dial(cx, cy, deg) {                     // the axis of a filter: an arrow at deg from z, which points up
    var ux = Math.sin(deg * RAD), uy = -Math.cos(deg * RAD), r = 13;
    return '<circle class="muted" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + r + '"/>' +
      ln("ref", cx, cy - r, cx, cy + r) + ln("line", cx - ux * (r - 3), cy - uy * (r - 3), cx + ux * (r - 9), cy + uy * (r - 9)) +
      head("fill-ink head", cx + ux * (r - 2), cy + uy * (r - 2), ux, uy);
  }
  function cos2(deg) { var c = Math.cos(deg * RAD / 2); return c * c; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p2 = cos2(v.a), last = p2, minus = 1 - p2;
      if (v.n === 3) {
        last = p2 * cos2(v.b - v.a);
        minus = p2 - last;
      }
      var direct = cos2(v.b), say;
      if (v.n !== 3) say = "two";
      else if (100 * last > 100 * direct + 0.05) say = "more";
      else if (100 * last < 100 * direct - 0.05) say = "less";
      else say = "same";
      return { p2: 100 * p2, out: 100 * last, minus: 100 * minus, direct: 100 * direct, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var n = v.n === 3 ? 3 : 2, axes = [0, v.a, v.b], frac = [1, m.p2 / 100, m.out / 100], k;
      out.push(tx("num", 8, 18, vi ? "Nguyên tử ra khỏi bộ lọc +z được tính là 100%." :
        "The atoms that leave the filter +z count as 100%.", "start"));
      // the beam from the oven into the first filter
      out.push(ln("path", 6, Y, X[0], Y, 1.6));
      for (k = 0; k < n; k++) {
        var x0 = X[k], x1 = X[k] + BW, lastBox = k === n - 1;
        out.push(rect("body", x0, Y - BH / 2, BW, BH));
        out.push(tx("lab", x0 + BW / 2, Y + 4, k === 0 ? "+" + it("z") : it("θ") + sub(String(k + 1))));
        out.push(dial(x0 + BW / 2, Y - BH / 2 - 26, axes[k]));
        out.push(tx("num", x0 + BW / 2, Y + BH / 2 + 14, k === 0 ? "0°" : t.num(axes[k], 0) + "°"));
        var pPlus = frac[k], pMinus = k === 0 ? 0 : frac[k - 1] - frac[k];
        var xe = lastBox ? x1 + 70 : X[k + 1];
        // the plus beam goes on to the next box; the minus beam bends down
        out.push(ln("path", x1, Y, xe, Y, width(pPlus)));
        if (lastBox) {
          out.push(ln("path", x1, Y + 4, x1 + 60, Y + 30, width(m.minus / 100)));
          out.push(tx("lab a", xe + 4, Y + 4, "+ " + t.num(m.out, 1) + "%", "start"));
          out.push(tx("lab a", x1 + 64, Y + 38, "− " + t.num(m.minus, 1) + "%", "start"));
        } else {
          out.push(ln("path", x1, Y + 4, x1 + 26, Y + 22, width(k === 0 ? 0.0 : pMinus)));
          out.push(ln("line", x1 + 22, Y + 28, x1 + 32, Y + 16, 3.2));
          out.push(tx("num", (x1 + xe) / 2 + 6, Y - 8, t.num(100 * pPlus, 1) + "%"));
        }
      }
      if (n === 3) {
        out.push(tx("num", 8, H - 10, (vi ? "Chỉ một bộ lọc ở " : "A single filter at ") + t.num(v.b, 0) + "°" +
          (vi ? " cho qua " : " passes ") + t.num(m.direct, 1) + "%.", "start"));
      }
      return out.join("");
    },
  };
})());
