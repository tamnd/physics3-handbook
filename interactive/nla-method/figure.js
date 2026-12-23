/* S14, chapter 13, fig:nla-method (sec:nla-method, ex:nla-bucket). The seven steps of the method for the bucket of
   ex:nla-bucket (BUCKET_* of figs/S14/_s14_13a.py): m = 5.0 kg on a light rope over a light smooth pulley, no air
   drag, g = 9.81 m/s^2, the free end pulled down by the hand with F. The rope passes on the pull, so F_T = F; the
   axis points up, and F_T - m g = m a gives a = (F_T - m g) / m; from rest the bucket rises 2.0 m in
   t = sqrt(2 x 2.0 m / a) while a > 0. The reader goes through the steps one at a time (the slider of the step is
   the "next" and "back" of the method) and sets the pull. As the still figs/S14/s14-13-method.py: a flow chart of
   seven boxes in two rows, and under each box what the step gives for the bucket: (1) the bucket on its rope with a
   dashed ring, (2) its free-body diagram to one scale (K px for each newton; the pull of the rope in the accent
   colour, the weight in ink), (3) the axis up, marked +, beside a thin arrow for a (12 px and 5 px for each m/s^2),
   (4) F_T - mg = ma, (5) F_T = F, (6) a = (F_T - mg)/m and its value, (7) the units and two limiting cases. The steps
   up to the one of the reader are drawn; that one has a tinted box, and the later ones are empty grey boxes. The
   start values, step 7 and 60 N, are the still and ex:nla-bucket: a = 2.19 m/s^2 up, 1.351 s for 2.0 m. */
phbFigure("nla-method", (function () {
  var G = 9.81, M = 5.0, RISE = 2.0, TOL = 1e-9;
  var W = 560, H = 342;
  var XS = [70, 205, 340, 475], BW = 122, BH = 24, R1 = 20, R2 = 206;   // the columns, a box, the rows of boxes
  var X7 = (XS[2] + XS[3]) / 2, W7 = XS[3] - XS[2] + BW, YB = R2 - 14;   // the wide box 7; the link of the rows
  var K = 0.8;                                                          // px for each newton in step 2
  var NAMES = [
    ["1 the bodies", "2 the diagrams", "3 the axes", "4 the second law", "5 the link", "6 solve", "7 check"],
    ["1 các vật", "2 các giản đồ lực", "3 các trục", "4 định luật II", "5 mối liên hệ", "6 giải", "7 kiểm tra"]
  ];
  var WORDS = { units: ["units", "đơn vị"], lim: ["limiting cases", "các trường hợp giới hạn"] };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, i) { return it(s) + '<tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  var FT = sub("F", "T"), MG = it("mg"), MINUS = " \u2212 ";
  var WIDE = ' style="stroke-width:1.9"';
  var THIN = ' style="stroke-width:1.1"';
  var SOFT = ' style="stroke:var(--accent, #a1381b);stroke-width:1.2"';
  var LATER = ' style="stroke:var(--ink-3, #6b6b6b);stroke-width:0.8;stroke-dasharray:3 2;fill:none"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var step = Math.max(1, Math.min(7, Math.round(v.step))), F = v.F, Wt = M * G, net = F - Wt, a, say;
      if (Math.abs(net) <= TOL) net = 0;
      a = net / M;
      if (step < 6) say = "s" + step;
      else if (step === 6) say = net > 0 ? "s6-up" : net < 0 ? "s6-down" : "s6-rest";
      else say = "s7";
      return { step: step, F: F, FT: F, W: Wt, net: net, a: a, t: a > 0 ? Math.sqrt(2 * RISE / a) : null, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = m.step, i, at = [[XS[0], R1], [XS[1], R1], [XS[2], R1], [XS[3], R1], [XS[0], R2], [XS[1], R2], [X7, R2]];
      // the boxes: drawn and named up to the step of the reader, which is tinted; the later ones empty and grey
      for (i = 0; i < 7; i++) {
        var w = i === 6 ? W7 : BW, x = at[i][0], y = at[i][1], cls = i + 1 === s ? "fill-soft" : "ground";
        out.push('<rect class="' + (i + 1 > s ? "bg" : cls) + '" x="' + f(x - w / 2) + '" y="' + f(y) + '" width="' +
          f(w) + '" height="' + f(BH) + '" rx="4"' + (i + 1 > s ? LATER : i + 1 === s ? SOFT : THIN) + "/>");
        out.push(tx(i + 1 === s ? "lab a" : i + 1 > s ? "num" : "lab", x, y + BH / 2 + 4, NAMES[vi][i]));
      }
      // the arrows between the boxes, and the link from the end of row one to the start of row two
      for (i = 0; i < 3; i++) out.push(arrow("vel", XS[i] + BW / 2, R1 + BH / 2, XS[i + 1] - BW / 2, R1 + BH / 2, THIN));
      out.push(arrow("vel", XS[0] + BW / 2, R2 + BH / 2, XS[1] - BW / 2, R2 + BH / 2, THIN));
      out.push(arrow("vel", XS[1] + BW / 2, R2 + BH / 2, X7 - W7 / 2, R2 + BH / 2, THIN));
      var xe = XS[3] + BW / 2 + 7, xs = XS[0] - BW / 2 - 7;
      out.push('<polyline class="line" points="' + f(XS[3] + BW / 2) + "," + f(R1 + BH / 2) + " " + f(xe) + "," +
        f(R1 + BH / 2) + " " + f(xe) + "," + f(YB) + " " + f(xs) + "," + f(YB) + " " + f(xs) + "," + f(R2 + BH / 2) +
        '" style="stroke-width:1.1"/>');
      out.push(arrow("vel", xs, R2 + BH / 2, XS[0] - BW / 2, R2 + BH / 2, THIN));
      var top = R1 + BH + 10, top2 = R2 + BH + 10;
      // 1: the bucket on its rope over the pulley, picked out by a dashed ring
      if (s >= 1) {
        var px = XS[0], py = top + 18, pr = 8, hx = px - pr, hy = top + 66, bt = hy + 9;
        out.push(ln("line", hx, py, hx, hy, THIN), ln("line", px + pr, py, px + pr, hy + 20, THIN));
        out.push('<path class="line" d="M ' + f(hx) + " " + f(py) + " A " + f(pr) + " " + f(pr) + " 0 0 1 " +
          f(px + pr) + " " + f(py) + '"' + THIN + "/>");
        out.push('<circle class="ground" cx="' + f(px) + '" cy="' + f(py) + '" r="' + f(pr) + '"' + THIN + "/>");
        out.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(py) + '" r="1.5"/>');
        out.push('<path class="line" d="M ' + f(hx - 12) + " " + f(bt) + " A 12 9 0 0 1 " + f(hx + 12) + " " + f(bt) +
          '" style="stroke-width:1"/>');
        out.push('<polygon class="ground" points="' + f(hx - 12) + "," + f(bt) + " " + f(hx + 12) + "," + f(bt) + " " +
          f(hx + 9) + "," + f(bt + 20) + " " + f(hx - 9) + "," + f(bt + 20) + '"' + THIN + "/>");
        out.push('<circle class="ref" cx="' + f(hx) + '" cy="' + f(bt + 8) + '" r="22"/>');
      }
      // 2: the free-body diagram of the bucket, to one scale
      if (s >= 2) {
        var dx = XS[1], dy = top + 82;
        if (m.FT > TOL) {
          out.push(arrow("force", dx, dy, dx, dy - K * m.FT));
          out.push(tx("lab a", dx + 6, dy - K * m.FT + 8, FT, "start"));
        }
        out.push(arrow("vel", dx, dy, dx, dy + K * m.W, WIDE));
        out.push('<circle class="dot" cx="' + f(dx) + '" cy="' + f(dy) + '" r="2.2"/>');
        out.push(tx("lab", dx + 6, dy + K * m.W + 2, MG, "start"));
      }
      // 3: the axis up, marked +, and a thin arrow for the acceleration (none when a = 0)
      if (s >= 3) {
        var ax = XS[2] - 18, ay0 = top + 124, ay1 = top + 8, cx = XS[2] + 18, cy = top + 70, al = 12 + 5 * Math.abs(m.a);
        out.push(arrow("vel", ax, ay0, ax, ay1, THIN));
        out.push(tx("lab", ax - 6, ay1 + 8, "+", "end"));
        if (m.a !== 0) {
          var dir = m.a > 0 ? -1 : 1, y2 = cy + dir * al / 2;
          out.push(arrow("vel", cx, cy - dir * al / 2, cx, y2, ' style="stroke-width:1.2"'));
          out.push(tx("lab", cx + 6, y2 + (dir < 0 ? 8 : 2), it("a"), "start"));
        } else out.push(tx("lab", cx - 4, cy + 4, it("a") + " = 0", "start"));
      }
      // 4: the second law along the axis
      if (s >= 4) out.push(tx("lab", XS[3], top + 66, FT + MINUS + MG + " = " + it("ma")));
      // 5: the link: the rope passes on the pull of the hand
      var Fs = t.num(m.F, Math.abs(m.F - Math.round(m.F)) < 1e-9 ? 0 : 2) + " N";
      if (s >= 5) out.push(tx("lab", XS[0], top2 + 44, FT + " = " + it("F") + " = " + Fs));
      // 6: solve
      if (s >= 6) {
        out.push(tx("lab", XS[1], top2 + 32, it("a") + " = (" + FT + MINUS + MG + ") / " + it("m")));
        out.push(tx("lab a", XS[1], top2 + 56, "= " + t.num(m.a, 2) + " m/s\u00b2"));
      }
      // 7: the units and two limiting cases; the case of the reader, if it is one, in the accent colour
      if (s >= 7) {
        var ux0 = XS[2] - 40, lx = XS[3] + 6;
        out.push(tx("num", ux0, top2 + 22, WORDS.units[vi]), tx("lab", ux0, top2 + 44, "N/kg = m/s\u00b2"));
        out.push(tx("num", lx, top2 + 22, WORDS.lim[vi]));
        out.push(tx(m.net === 0 ? "lab a" : "lab", lx, top2 + 44, FT + " = " + MG + ": " + it("a") + " = 0"));
        out.push(tx(m.F === 0 ? "lab a" : "lab", lx, top2 + 66, FT + " = 0: " + it("a") + " = \u2212" + it("g")));
      }
      return out.join("");
    }
  };
})());
