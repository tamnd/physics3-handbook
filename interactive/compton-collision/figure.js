/* Q1, chapter 5, fig:xry-compton-collision. A photon of the energy E meets a free electron at rest and leaves at the
   angle theta with the wavelength lambda' = lambda + lambda_C (1 - cos theta), thm:xry-compton. The arrows are to
   scale: p has a fixed length, p' = p lambda/lambda', and p_e = p - p' leaves at the angle phi on the other side.
   At the bottom left two waves with periods in the ratio lambda'/lambda show the longer wavelength of the photon.
   The start values, 17.4 keV and 60 degrees, are those of the still picture figs/Q1/q1-05-compton-collision.py. */
phbFigure("compton-collision", (function () {
  var H_ = 6.62607015e-34, C = 299792458, EC = 1.602176634e-19, ME = 9.1093837139e-31;
  var HC = H_ * C / EC * 1e9, LC = H_ / (ME * C) * 1e12, RAD = Math.PI / 180;   // keV pm, and pm
  var W = 400, H = 240, OX = 168, OY = 120, LP = 100;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 7, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // a wavy arrow of light from (x1, y1) to (x2, y2), with the period per (px) and a straight tip
  function wavy(c, hc, x1, y1, x2, y2, per) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, pts = [], s;
    for (s = 0; s <= n - 9; s += 1) {
      var a = 3 * Math.sin(2 * Math.PI * s / per);
      pts.push(f(x1 + ux * s - uy * a) + "," + f(y1 + uy * s + ux * a));
    }
    pts.push(f(x2 - ux * 7) + "," + f(y2 - uy * 7));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>' + head(hc, x2, y2, ux, uy);
  }
  function arc(r, a0, a1) {          // an arc about the electron from the angle a0 to a1 (degrees, up is positive)
    var x0 = OX + r * Math.cos(a0 * RAD), y0 = OY - r * Math.sin(a0 * RAD);
    var x1 = OX + r * Math.cos(a1 * RAD), y1 = OY - r * Math.sin(a1 * RAD);
    var big = Math.abs(a1 - a0) > 180 ? 1 : 0, sweep = a1 > a0 ? 0 : 1;
    return '<path class="muted" d="M ' + f(x0) + " " + f(y0) + " A " + r + " " + r + " 0 " + big + " " + sweep + " " +
      f(x1) + " " + f(y1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lam = HC / v.E, th = v.th * RAD, lam2 = lam + LC * (1 - Math.cos(th)), r = lam / lam2;
      var phi = Math.atan2(r * Math.sin(th), 1 - r * Math.cos(th)) / RAD, share = (1 - r) * 100;
      return { lam: lam, lam2: lam2, dlam: lam2 - lam, phi: phi, share: share,
        say: v.th === 180 ? "back" : (share < 10 ? "small" : "large") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = m.lam / m.lam2, th = v.th * RAD, k;
      // near 180 degrees p' would lie on the incoming arrow, so it is moved down by up to 12 px, still parallel
      var off = v.th > 140 ? 12 * (v.th - 140) / 40 : 0;
      var qx = OX + LP * r * Math.cos(th), qy = OY - LP * r * Math.sin(th) + off;    // the tip of p'
      var ex = OX + LP * (1 - r * Math.cos(th)), ey = OY + LP * r * Math.sin(th); // the tip of p_e
      out.push(ln("ref", OX, OY, OX + 150, OY));
      out.push(wavy("muted", "fill-ink head", OX - LP - 6, OY, OX - 6, OY, 12));
      out.push(tx("lab vel", OX - LP / 2 - 6, OY - 10, "p"));
      out.push(wavy("path", "fill-a head", OX, OY + off, qx, qy, 12));
      if (v.th > 140) {
        out.push(tx("lab vel a", qx - 4, qy + 16, "p′", "end"));
      } else {
        out.push(tx("lab vel a", qx + 8 * Math.cos(th) + 4, qy - 8 * Math.sin(th) - 2, "p′",
          v.th > 100 ? "end" : "start"));
      }
      var n = Math.hypot(ex - OX, ey - OY);
      if (n > 9) {
        out.push(ln("line", OX, OY, ex - (ex - OX) / n * 7, ey - (ey - OY) / n * 7),
          head("fill-ink head", ex, ey, (ex - OX) / n, (ey - OY) / n));
        out.push(tx("lab vel", ex + 6, ey + 12, 'p<tspan class="sub" dy="3">e</tspan>', "start"));
      }
      out.push('<circle class="dot" cx="' + OX + '" cy="' + OY + '" r="3"/>');
      out.push(arc(24, 0, v.th), tx("lab", OX + 32 * Math.cos(th / 2), OY - 32 * Math.sin(th / 2) + 4, it("θ")));
      if (m.phi > 2) {
        var h = (m.phi < 16 ? m.phi + 9 : m.phi / 2) * RAD;          // a thin angle gets its label below p_e
        out.push(arc(30, -m.phi, 0), tx("lab", OX + 40 * Math.cos(h), OY + 40 * Math.sin(h) + 4, it("φ")));
      }
      // top left: the energy, the ratio and the dot of the electron
      out.push(tx("lab", 8, 18, it("E") + " = " + t.num(v.E, 1) + " keV", "start"));
      out.push(tx("lab a", 8, 34, it("λ") + "′/" + it("λ") + " = " + t.num(1 / r, 3), "start"));
      out.push('<circle class="dot" cx="11" cy="47" r="3"/>',
        tx("num", 18, 50, vi ? "electron, lúc đầu đứng yên" : "electron, at rest at first", "start"));
      // bottom left: the two waves, drawn with periods in the ratio lambda'/lambda
      [[198, "muted", 1, it("λ")], [222, "path", 1 / r, it("λ") + "′"]].forEach(function (w) {
        var pts = [];
        for (k = 0; k <= 130; k++) pts.push(f(28 + k) + "," + f(w[0] - 4 * Math.sin(2 * Math.PI * k / (10 * w[2]))));
        out.push('<polyline class="' + w[1] + '" points="' + pts.join(" ") + '"/>');
        out.push(tx("lab", 8, w[0] + 4, w[3], "start"));
      });
      return out.join("");
    },
  };
})());
