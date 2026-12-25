/* M3, chapter 1, fig:cns-lever-block. A bottle of mass m = 1.5 kg hangs from the lower block of a pulley block with n
   strands, as in ex:cns-pulley-block (n = 4). The reader sets n, the pull F of the hand and the virtual displacement
   delta s of the hand, down positive. The bottle then rises by delta s/n. Three bars give the virtual work of the pull,
   F delta s, of the weight, -m g delta s/n, and their sum delta W, in mJ, eq:cns-virtual-work. The sum is zero for
   every delta s only when F = m g/n; the figure calls the pull balanced when it is within 0.01 N of m g/n, the step of
   the slider. Left, the block with the strands, the hand and the bottle; the pull is drawn at 3 px per newton and the
   dashed arrows are the virtual displacements at 2.5 px per centimetre. Right, the bars on a scale of 100, 200, 500,
   1000 or 2000 mJ, the smallest that holds them. */
phbFigure("cns-virtual", (function () {
  var G = 9.81, M = 1.5, MG = M * G;
  var W = 360, H = 200, YU = 22, YL = 100, XH = 146, YH = 112, ZY = 100, BH = 70;
  var SCALES = [100, 200, 500, 1000, 2000];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return { bx: bx, by: by, poly: '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>' };
  }
  function arrow(c, x1, y1, x2, y2) {
    if (Math.abs(x2 - x1) + Math.abs(y2 - y1) < 0.5) return "";
    var h = head(c + " head", x1, y1, x2, y2);
    return ln(c, x1, y1, h.bx, h.by) + h.poly;
  }
  function darrow(x1, y1, x2, y2) {                    // a virtual displacement: dashed, with a solid head
    if (Math.abs(x2 - x1) + Math.abs(y2 - y1) < 2) return "";
    var h = head("fill-ink", x1, y1, x2, y2);
    return ln("alt", x1, y1, h.bx, h.by) + h.poly;
  }
  function rect(c, x0, y0, x1, y1) {
    return '<rect class="' + c + '" x="' + f(Math.min(x0, x1)) + '" y="' + f(Math.min(y0, y1)) + '" width="' +
      f(Math.abs(x1 - x0)) + '" height="' + f(Math.abs(y1 - y0)) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var DS = "δ" + it("s");

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), need = MG / n;
      var wf = 10 * v.F * v.ds, ww = -10 * MG * v.ds / n;
      var say = Math.abs(v.F - need) < 0.01 ? "balanced" : v.F > need ? "rises" : "falls";
      return { wf: wf, ww: ww, dw: wf + ww, need: need, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var n = Math.round(v.n);
      // the ceiling, the upper block, the strands, the lower block and the bottle
      out.push(rect("ground", 30, 6, 130, 12), ln("line", 80, 12, 80, YU));
      out.push(rect("body", 40, YU, 120, YU + 14), rect("body", 40, YL, 120, YL + 14));
      for (k = 0; k < n; k++) {
        var x = 48 + (k + 0.5) * 64 / n;
        out.push(ln("line", x, YU + 14, x, YL));
      }
      out.push(ln("line", 120, YU + 7, XH, YU + 7), ln("line", XH, YU + 7, XH, YH));
      out.push(ln("line", 80, YL + 14, 80, 128), rect("soft", 62, 128, 98, 176));
      out.push(tx("num", 80, 156, t.num(M, 1) + " kg"));
      // the hand, the pull and the virtual displacements
      out.push('<circle class="dot" cx="' + f(XH) + '" cy="' + f(YH) + '" r="3.5"/>');
      if (v.F > 0) {
        out.push(arrow("force", XH, YH, XH, YH + 3 * v.F));
        out.push(tx("lab", XH + 6, YH + 3 * v.F, it("F"), "start"));
      }
      out.push(darrow(XH - 10, YH, XH - 10, YH + 2.5 * v.ds));
      if (Math.abs(v.ds) >= 1) out.push(tx("lab", XH - 14, YH + 1.25 * v.ds + 4, DS, "end"));
      out.push(darrow(108, 150, 108, 150 - 2.5 * v.ds / n));
      if (Math.abs(v.ds) >= 1) out.push(tx("lab", 112, 150 - 1.25 * v.ds / n + 4, DS + "/" + n, "start"));
      out.push(tx("num", 80, 194, (vi ? "cần " : "needs ") + it("F") + " = " + t.num(m.need, 2) + " N"));
      // the bars of the virtual work on one scale
      var big = Math.max(Math.abs(m.wf), Math.abs(m.ww), Math.abs(m.dw)), full = SCALES[SCALES.length - 1];
      for (k = SCALES.length - 1; k >= 0; k--) if (SCALES[k] >= big) full = SCALES[k];
      var X0 = 214, X1 = 352;
      [-1, -0.5, 0.5, 1].forEach(function (q) {
        out.push(ln("grid", X0, ZY - BH * q, X1, ZY - BH * q));
        out.push(tx("num", X0 - 4, ZY - BH * q + 3.5, (q < 0 ? "−" : "") + t.num(Math.abs(q * full), 0), "end"));
      });
      out.push(tx("num", X0 - 4, ZY + 3.5, "0", "end"), tx("num", X0 - 4, ZY - BH - 10, "mJ", "end"));
      [[m.wf, "fill-ink", it("F") + DS], [m.ww, "fill-ink", "−" + it("mg") + DS + "/" + n],
        [m.dw, "fill-a", "δ" + it("W")]].forEach(function (b, i) {
        var xc = X0 + 26 + 44 * i, h = BH * b[0] / full;
        out.push(rect(b[1], xc - 12, ZY, xc + 12, ZY - h));
        out.push(tx(i === 2 ? "num a" : "num", xc, ZY - h + (h >= 0 ? -3 : 11), t.num(b[0], 1).replace("-", "−")));
        out.push(tx("lab", xc, H - 4, b[2]));
      });
      out.push(ln("axis", X0, ZY, X1, ZY));
      return out.join("");
    },
  };
})());
