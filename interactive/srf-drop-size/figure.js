/* B1, chapter 8, fig:srf-drop-size. A drop of water at 20 °C resting on paraffin wax (theta_c = 107°), cut through
   its axis. The reader sets the largest half-width R of the drop, on a log scale from 0.1 mm to 10 cm. The shape is
   that of figs/B1/_b1_08.py: with z the depth under the apex, s the length along the profile, phi the angle of the
   tangent and b the radius of curvature at the apex, dx/ds = cos(phi), dz/ds = sin(phi),
   dphi/ds = 2/b + z/l_c^2 - sin(phi)/x, followed by RK4 until phi = theta_c. The b that gives the half-width R is
   found by bisection in ln b, as drop_of_width() does. Here the search uses 30 halvings with steps of
   min(b, l_c)/80, to keep the slider quick, and the final profile has steps of min(b, l_c)/400.
   l_c = sqrt(gamma/(rho g)) = 2.72 mm with gamma = 0.0727 N/m, rho = 998.2 kg/m^3 and g = 9.81 m/s^2 (LC of
   _b1_08.py). A wide drop is a puddle whose thickness tends to e = 2 l_c sin(theta_c/2) = 4.37 mm (eq:srf-puddle).
   e is computed with l_c rounded to 2.72 mm, as the text prints it; the unrounded l_c gives 4.38 mm. Each setting
   is drawn at its own scale, with a scale bar; the dashed line is the height e when it fits. */
phbFigure("srf-drop-size", (function () {
  var LC = Math.sqrt(2 * 0.0727 / (998.2 * 9.81) / 2) * 1000, TH = 107 * Math.PI / 180;   // LC in mm
  var E = 2 * 2.72 * Math.sin(TH / 2);   // with l_c rounded to 2.72 mm, as the text prints it
  var W = 460, H = 240, XC = 230, YW = 190, BW = 400, BH = 140;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }

  // The right half of the profile, in units of l_c, from the apex to the contact line: points [x, depth z].
  // With keep false it returns only the largest x, for the search.
  function sessile(b, ds, keep) {
    var x = 0, z = 0, phi = 0, pts = [[0, 0]], xmax = 0, n = 0;
    function rhs(x, z, p) {
      return [Math.cos(p), Math.sin(p), 2 / b + z - (x > 1e-12 ? Math.sin(p) / x : 1 / b)];
    }
    while (phi < TH && n < 200000) {
      var k1 = rhs(x, z, phi);
      var k2 = rhs(x + ds / 2 * k1[0], z + ds / 2 * k1[1], phi + ds / 2 * k1[2]);
      var k3 = rhs(x + ds / 2 * k2[0], z + ds / 2 * k2[1], phi + ds / 2 * k2[2]);
      var k4 = rhs(x + ds * k3[0], z + ds * k3[1], phi + ds * k3[2]);
      var nx = x + ds / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]);
      var nz = z + ds / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]);
      var np = phi + ds / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]);
      if (np >= TH) {
        var q = (TH - phi) / (np - phi);
        x += q * (nx - x); z += q * (nz - z); phi = TH;
      } else {
        x = nx; z = nz; phi = np;
      }
      if (x > xmax) xmax = x;
      if (keep) pts.push([x, z]);
      n++;
    }
    return keep ? pts : xmax;
  }
  // the half profile of the drop of largest half-width w (units of l_c), as drop_of_width() of _b1_08.py
  function dropOfWidth(w) {
    var lo = Math.log(w * 0.2), hi = 1.5 * w + 10, k, mid, b;
    for (k = 0; k < 30; k++) {
      mid = (lo + hi) / 2;
      b = Math.exp(mid);
      if (sessile(b, Math.min(b, 1) / 80, false) < w) lo = mid; else hi = mid;
    }
    b = Math.exp((lo + hi) / 2);
    return sessile(b, Math.min(b, 1) / 400, true);
  }
  function bar(mm) {   // a scale bar of 1, 2 or 5 times a power of ten, 50 to 125 px long
    var p = Math.pow(10, Math.floor(Math.log(125 / mm) / Math.LN10)), k, c = [5, 2, 1];
    for (k = 0; k < 3; k++) if (c[k] * p * mm <= 125) return c[k] * p;
    return p;
  }

  var cache = { lg: null };
  function shape(lg) {
    if (cache.lg !== lg) {
      var r = Math.pow(10, lg), half = dropOfWidth(r / LC), zmax = half[half.length - 1][1];
      cache = { lg: lg, r: r, half: half, hgt: zmax * LC };
    }
    return cache;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shape(v.lg), q = s.r / LC;
      return { r: s.r, hgt: s.hgt, ratio: q, e: E,
               say: q < 0.5 ? "round" : q < 3 ? "sag" : "puddle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = shape(v.lg);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var sc = Math.min(BW / (2 * s.r), BH / s.hgt), zmax = s.half[s.half.length - 1][1], pts = [], k, p;
      var step = Math.max(1, Math.floor(s.half.length / 300));
      for (k = s.half.length - 1; k >= 0; k -= step) {
        p = s.half[k]; pts.push(f(XC - p[0] * LC * sc) + "," + f(YW - (zmax - p[1]) * LC * sc));
      }
      for (k = 0; k < s.half.length; k += step) {
        p = s.half[k]; pts.push(f(XC + p[0] * LC * sc) + "," + f(YW - (zmax - p[1]) * LC * sc));
      }
      p = s.half[s.half.length - 1]; pts.push(f(XC + p[0] * LC * sc) + "," + f(YW));
      out.push('<rect class="ground" x="10" y="' + f(YW) + '" width="' + f(W - 20) + '" height="14"/>');
      out.push('<polygon class="soft" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", W - 16, YW + 11, vi ? "sáp" : "wax", "end"));
      if (E * sc < BH + 30) {
        var ye = YW - E * sc;
        out.push(ln("ref", 20, ye, W - 20, ye));
        out.push(tx("lab", W - 20, ye - 5, it("e") + " = " + t.num(E, 2) + " mm", "end"));
      }
      var L = bar(sc);
      out.push(ln("line", 20, YW + 30, 20 + L * sc, YW + 30), ln("line", 20, YW + 26, 20, YW + 34),
        ln("line", 20 + L * sc, YW + 26, 20 + L * sc, YW + 34));
      out.push(tx("lab", 28 + L * sc, YW + 34, t.num(L, L < 0.1 ? 2 : L < 1 ? 1 : 0) + " mm", "start"));
      out.push(tx("lab", 20, 22, it("R") + " = " + t.num(s.r, s.r < 1 ? 2 : s.r < 10 ? 1 : 0) + " mm, " + it("R") +
        "/" + it("ℓ") + sub("c", " = " + t.num(m.ratio, 2)), "start"));
      return out.join("");
    },
  };
})());
