/* A1, chapter 4, fig:tel-rayleigh. Two stars of equal brightness seen through a round opening, as the middle column
   of figs/A1/a1-04-rayleigh.py: on top the image, filled at 0.1, 0.3, 0.5, 0.7 and 0.9 of its brightest point,
   darker for more light; below it the cut through both stars, the two single patterns (dashed) and their sum
   (solid), each over the peak of the sum. The light of two stars does not interfere, so the intensities add
   (eq:itf-incoherent), and each star gives the Airy pattern [2 J1(x)/x]^2 with x = pi D theta/lambda (eq:tel-airy).
   The angles of the figure are at most 0.005 rad, so sin(theta) = theta to 5 parts in a million on the whole range
   of the sliders, and the small-angle form holds everywhere; u = theta D/lambda is the angle in units of lambda/D.
   J1 is its power series up to x = 12 and the asymptotic series of Hankel beyond, stopped at its smallest term.
   Against the integral (1/pi) int_0^pi cos(t - x sin t) dt of figs/A1/_a1_04.py, done by the trapezoid rule on
   enough points to be exact, the two agree to 1e-12 for x up to 3000. The first zero of J1 by bisection is
   x1 = 3.8317 (u = 1.2197), and the first bright ring has 0.0175 of the peak (eq:tel-airy, exr:tel-airy-grid).
   The reader sets the aperture D (log scale, the pupil of 3 mm to the ELT of 39 m), the wavelength lambda (400 to
   2500 nm) and the separation of the stars in arcseconds (log scale). The model gives the Rayleigh limit
   theta_R = 1.22 lambda/D (eq:tel-rayleigh), the separation over theta_R, and the dip: the sum halfway between the
   stars over its peak. Closer than the point where the middle of the sum stops being a minimum (A''(s/2) = 0, at
   0.776 theta_R, the 0.78 of the text) the sum has one peak and the dip is 1. The pair is resolved by the rule of
   Rayleigh at theta_R and beyond. The axis is in arcseconds about the middle. It runs over s/2 + 2.39 lambda/D on each
   side, s the separation in units of lambda/D, which is the still box of +-3 lambda/D at theta_R. When s is more
   than 12, the axis keeps the scale of s = 12 and is broken in the middle, each half showing one star from
   2.39 lambda/D outside it to 6 lambda/D inside it, and the drawing says so. The image is to scale, the same in both
   directions. The start values put the pair at the Rayleigh limit of a mirror of 2.4 m (Hubble, ex:tel-hubble) at
   500 nm: 10^0.3802 m, and 10^-1.2805 arcsec, 0.9999 theta_R, where the still has 1.2197/1.22 = 0.9997; the sum
   dips to 0.735 of its peaks, and the picture is the middle column of the still. The dip moves by 0.0016 for each
   0.1 percent of the separation, so the start values are chosen for the 0.735 of the still: 1.22 lambda/D exactly
   gives 0.7346. */
phbFigure("tel-rayleigh", (function () {
  var W = 600, H = 456, CX = 310, HALF = 260;
  var IT = 12, IB = 188;                                // the image: top and bottom (px)
  var Y0 = 372, YK = 136;                               // the cut: I = 0 at Y0, the peak of the sum YK above it
  var ARCSEC = 648000 / Math.PI, KR = 1.22;             // arcseconds in a radian; theta_R = 1.22 lambda/D
  var SIDE = 2.39, INNER = 6, SB = 12;                  // in units of lambda/D, as the header says
  var LEVELS = [0.1, 0.3, 0.5, 0.7, 0.9], OPAC = [0.15, 0.32, 0.49, 0.66, 0.83];  // tint 0.85 - 0.17 j of the still

  // the Bessel function J1: the power series for |x| <= 12, the asymptotic series of Hankel beyond
  function j1(x) {
    var ax = Math.abs(x), sg = x < 0 ? -1 : 1, k;
    if (ax <= 12) {
      var h = ax / 2, term = h, sum = h;
      for (k = 1; k < 80; k++) {
        term *= -h * h / (k * (k + 1));
        sum += term;
        if (Math.abs(term) < 1e-17 * Math.abs(sum)) break;
      }
      return sg * sum;
    }
    var P = 1, Q = 0, a = 1;
    for (k = 1; k < 60; k++) {
      var nx = a * (4 - (2 * k - 1) * (2 * k - 1)) / (8 * k * ax);
      if (k > 1 && Math.abs(nx) > Math.abs(a)) break;     // the smallest term is the last one
      a = nx;
      if (k % 2 === 1) Q += ((k - 1) / 2) % 2 === 0 ? a : -a;
      else P += (k / 2) % 2 === 0 ? a : -a;
      if (Math.abs(a) < 1e-17) break;
    }
    var chi = ax - 0.75 * Math.PI;
    return sg * Math.sqrt(2 / (Math.PI * ax)) * (P * Math.cos(chi) - Q * Math.sin(chi));
  }
  // the Airy pattern over its peak at u = theta D/lambda (eq:tel-airy with x = pi u)
  function airy(u) {
    var x = Math.PI * Math.abs(u);
    if (x < 1e-8) return 1;
    var g = 2 * j1(x) / x;
    return g * g;
  }
  function pair(x, h) { return airy(x - h) + airy(x + h); }
  // for the drawing only: a table of the pattern on steps of 0.0005 up to u = 8, read by straight lines (to 1e-6)
  var TS = 0.0005, TAB = [];
  for (var q = 0; q <= 8 / TS + 1; q++) TAB.push(airy(q * TS));
  function fast(u) {
    var a = Math.abs(u) / TS, q = Math.floor(a);
    return a >= 8 / TS ? airy(u) : TAB[q] + (a - q) * (TAB[q + 1] - TAB[q]);
  }
  // the maximum of fn on [a, b] by golden sections
  function golden(fn, a, b) {
    var r = (Math.sqrt(5) - 1) / 2, c = b - r * (b - a), d = a + r * (b - a), fc = fn(c), fd = fn(d);
    for (var i = 0; i < 90; i++) {
      if (fc > fd) { b = d; d = c; fd = fc; c = b - r * (b - a); fc = fn(c); }
      else { a = c; c = d; fc = fd; d = a + r * (b - a); fd = fn(d); }
    }
    return (a + b) / 2;
  }
  // the first zero of J1 between 3 and 4.5 by bisection, and the height of the first bright ring
  var X1 = (function () {
    var a = 3, b = 4.5;
    for (var i = 0; i < 100; i++) { var m = (a + b) / 2; if (j1(a) * j1(m) > 0) a = m; else b = m; }
    return (a + b) / 2;
  })();
  var RING = airy(golden(airy, 1.3, 2.2));
  // the half separation h where the middle of the sum stops being a minimum: A''(h) = 0, by bisection
  var HSP = (function () {
    var e = 1e-4, a = 0.3, b = 0.6;
    function d2(h) { return airy(h + e) - 2 * airy(h) + airy(h - e); }
    for (var i = 0; i < 60; i++) { var m = (a + b) / 2; if (d2(m) < 0) a = m; else b = m; }
    return (a + b) / 2;
  })();
  // the peak of the sum for the half separation h (in units of lambda/D)
  function peakOf(h) {
    var lo = h > 2 ? h - 1 : 0, hi = h + 0.5, n = 200, best = lo, bv = -1, i;
    for (i = 0; i <= n; i++) {
      var x = lo + (hi - lo) * i / n, y = pair(x, h);
      if (y > bv) { bv = y; best = x; }
    }
    var st = (hi - lo) / n, xm = golden(function (x) { return pair(x, h); }, Math.max(0, best - st), best + st);
    return Math.max(bv, pair(xm, h));
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function thR() { return it("θ") + '<tspan class="sub" dy="3">R</tspan><tspan dy="-3">\u200b</tspan>'; }
  // three significant figures, with the decimal mark of the language
  // (spaces between the groups of three digits from 10 000 up, as the text)
  function sig(x, vi) {
    var s = x.toPrecision(3);
    if (s.indexOf("e") >= 0) s = String(Number(s));
    if (x >= 1e4) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, " ");
    return vi ? s.replace(".", ",") : s;
  }
  function dstr(D, vi, word) {
    var mm = D < 1, s = sig(mm ? D * 1000 : D, vi);
    return s + " " + (word ? (mm ? "milimét" : "mét") : (mm ? "mm" : "m"));
  }
  // two arrow heads facing out at x1 and x2 on the level y
  function heads(x1, x2, y) {
    var dx = x2 > x1 ? 5 : -5;
    return '<polygon class="dot" points="' + f(x1) + "," + f(y) + " " + f(x1 + dx) + "," + f(y - 2.5) + " " +
      f(x1 + dx) + "," + f(y + 2.5) + '"/>' + '<polygon class="dot" points="' + f(x2) + "," + f(y) + " " +
      f(x2 - dx) + "," + f(y - 2.5) + " " + f(x2 - dx) + "," + f(y + 2.5) + '"/>';
  }
  // the mark of a break across a level line at (x, y): two short slanted strokes
  function brk(x, y) {
    return ln("line", x - 5, y + 4, x - 1, y - 4, ' style="stroke-width:1.2"') +
      ln("line", x + 1, y + 4, x + 5, y - 4, ' style="stroke-width:1.2"');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var D = Math.pow(10, v.lD), lam = v.lam * 1e-9, sep = Math.pow(10, v.lsep);
      var thRrad = KR * lam / D, th = thRrad * ARCSEC, ratio = sep / th;
      var h = sep / ARCSEC * D / lam / 2, merged = h < HSP;
      var peak = merged ? 2 * airy(h) : peakOf(h), dip = 2 * airy(h) / peak;
      var say = merged ? "merged" : ratio < 0.995 ? (dip > 0.9995 ? "shallow" : "dip") : ratio < 1.005 ? "limit"
        : 2 * h > SB ? "far" : "resolved";
      return {
        D: D, lam: v.lam, thR_rad: thRrad, thR: th, sep: sep, ratio: ratio, dip: dip, peak: peak, sp: 2 * HSP / KR,
        x1: X1, u1: X1 / Math.PI, ring: RING,
        D_en: dstr(D, false, false), D_vi: dstr(D, true, true), thR_en: sig(th, false), thR_vi: sig(th, true),
        sep_en: sig(sep, false), sep_vi: sig(sep, true), ratio_en: sig(ratio, false), ratio_vi: sig(ratio, true),
        say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var lamD = v.lam * 1e-9 / m.D * ARCSEC;            // arcseconds in one lambda/D
      var h = m.sep / lamD / 2, broken = 2 * h > SB, Hu = broken ? SIDE + INNER : h + SIDE, K = HALF / Hu;
      var pk = m.peak, i, j;
      // the place of u on the page, and back; the windows of u that the page shows
      function X(u) { return broken ? CX + (u < 0 ? u + h - INNER : u - h + INNER) * K : CX + u * K; }
      function U(x) { return broken ? (x < CX ? (x - CX) / K - h + INNER : (x - CX) / K + h - INNER) : (x - CX) / K; }
      var wins = broken ? [[-h - SIDE, -h + INNER - 3 / K], [h - INNER + 3 / K, h + SIDE]] : [[-Hu, Hu]];
      function Yc(i) { return Y0 - YK * i; }

      // the image: cells of 2 px, filled by the band of the levels that holds the sum, in runs along each row
      var cell = 2, rows = (IB - IT) / cell, cols = 2 * HALF / cell;
      for (j = 0; j < rows / 2; j++) {
        var w = (IB - IT) / 2 - (j + 0.5) * cell, wu = w / K, run = 0, from = 0;
        for (i = 0; i <= cols; i++) {
          var band = 0;
          if (i < cols) {
            var u = U(CX - HALF + (i + 0.5) * cell), r1 = Math.sqrt((u + h) * (u + h) + wu * wu), r2 = Math.sqrt((u - h) * (u - h) + wu * wu);
            if (Math.min(r1, r2) < 1.1) {
              var fv = (fast(r1) + fast(r2)) / pk;
              while (band < 5 && fv >= LEVELS[band]) band++;
            }
          }
          if (band !== run) {
            if (run > 0) {
              [IT + j * cell, IB - (j + 1) * cell].forEach(function (y) {
                out.push('<rect class="fill-ink" shape-rendering="crispEdges" fill-opacity="' + OPAC[run - 1] + '" x="' +
                  f(CX - HALF + from * cell) + '" y="' + f(y) + '" width="' + f((i - from) * cell) + '" height="' + cell + '"/>');
              });
            }
            run = band;
            from = i;
          }
        }
      }
      out.push('<rect class="muted" x="' + (CX - HALF) + '" y="' + IT + '" width="' + 2 * HALF + '" height="' +
        (IB - IT) + '"/>');
      if (broken) {
        out.push('<rect class="bg" x="' + (CX - 3) + '" y="' + (IT - 2) + '" width="6" height="' + (IB - IT + 4) + '"/>');
        out.push(brk(CX, IT), brk(CX, IB));
      }

      // the cut: the grid, the axes and the scales
      out.push(ln("grid", CX - HALF, Yc(0.5), CX + HALF, Yc(0.5)), ln("grid", CX - HALF, Yc(1), CX + HALF, Yc(1)));
      if (broken) {
        out.push(ln("axis", CX - HALF, Y0, CX - 3, Y0), ln("axis", CX + 3, Y0, CX + HALF, Y0), brk(CX, Y0));
        [-1, 1].forEach(function (sg) {
          var x = X(sg * h);
          out.push(ln("tick", x, Y0, x, Y0 + 4), tx("num", x, Y0 + 15, (sg < 0 ? "−" : "") + sig(m.sep / 2, vi)));
        });
        out.push(tx("num", CX, Y0 + 30, vi ? "trục bị ngắt giữa hai ngôi sao" : "axis broken between the stars"));
      } else {
        out.push(ln("axis", CX - HALF, Y0, CX + HALF, Y0));
        var Hs = Hu * lamD, raw = 2 * Hs / 6, e = Math.floor(Math.log10(raw)), b = raw / Math.pow(10, e);
        var st = (b < 1.5 ? 1 : b < 3.5 ? 2 : b < 7.5 ? 5 : 10) * Math.pow(10, e);
        var dg = Math.max(0, -Math.floor(Math.log10(st) + 1e-9));
        for (i = Math.ceil(-Hs / st - 1e-9); i <= Math.floor(Hs / st + 1e-9); i++) {
          var xt = CX + i * st / lamD * K;
          out.push(ln("tick", xt, Y0, xt, Y0 + 4), tx("num", xt, Y0 + 15, t.num(i * st, dg)));
        }
      }
      out.push(ln("axis", CX - HALF, Y0, CX - HALF, Yc(1.08)));
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", CX - HALF - 4, Yc(y), CX - HALF, Yc(y)),
          tx("num", CX - HALF - 7, Yc(y) + 3.5, t.num(y, y === 0.5 ? 1 : 0), "end"));
      });
      out.push(tx("lab", CX - HALF - 7, Yc(1.08) - 4, it("I"), "end"));
      out.push(tx("lab", CX + HALF, Y0 + 30, it("θ") + " (″)", "end"));

      // the two single patterns (dashed) and the sum (solid), each over the peak of the sum
      wins.forEach(function (wn) {
        var n = 360, p1 = [], p2 = [], ps = [];
        for (var k = 0; k <= n; k++) {
          var u = wn[0] + (wn[1] - wn[0]) * k / n, a1 = fast(u + h), a2 = fast(u - h), x = f(X(u));
          p1.push(x + "," + f(Yc(a1 / pk)));
          p2.push(x + "," + f(Yc(a2 / pk)));
          ps.push(x + "," + f(Yc((a1 + a2) / pk)));
        }
        out.push('<polyline class="alt" points="' + p1.join(" ") + '"/>', '<polyline class="alt" points="' +
          p2.join(" ") + '"/>', '<polyline class="path" points="' + ps.join(" ") + '"/>');
      });

      // the Rayleigh limit: from the left star to its first dark ring, where the other star sits at theta_R
      var xa = X(-h), xr = X(-h + KR), ya = Yc(1.2);
      out.push(ln("ref", xr, Y0, xr, ya + 4), ln("line", xa, ya, xr, ya, ' style="stroke-width:1"'), heads(xa, xr, ya));
      out.push(ln("ref", xa, Yc(1) - 2, xa, ya + 4));
      out.push(tx("lab", (xa + xr) / 2, ya - 6, thR()));
      // the middle of the sum, and the dip
      if (!broken) {
        var ym = Yc(m.dip);
        out.push('<circle class="dot-a" cx="' + f(CX) + '" cy="' + f(ym) + '" r="3.2"/>');
        if (m.say === "merged") out.push(tx("lab", CX + 8, ym - 6, vi ? "một đỉnh" : "one peak", "start"));
        else out.push(tx("lab", CX, m.dip < 0.25 ? ym - 9 : ym + 16, t.num(m.dip, 3)));  // above the dot when it sits near the axis
      }

      // the numbers and the verdict
      var lam = t.num(v.lam, 0) + " nm", th = sig(m.thR, vi), sp = sig(m.sep, vi), ra = sig(m.ratio, vi);
      out.push(tx("lab", CX - HALF, H - 26, it("D") + " = " + dstr(m.D, vi, false) + ",  " + it("λ") + " = " + lam +
        ",  " + thR() + " = " + (vi ? "1,22" : "1.22") + " " + it("λ") + "/" + it("D") + " = " + th + "″", "start"));
      var verdict = {
        resolved: vi ? "được phân giải" : "resolved", far: vi ? "được phân giải" : "resolved",
        limit: vi ? "vừa được phân giải" : "barely resolved",
        dip: vi ? "không được phân giải, còn chỗ lõm" : "not resolved, a dip remains",
        shallow: vi ? "không được phân giải, còn chỗ lõm" : "not resolved, a dip remains",
        merged: vi ? "không được phân giải, một đỉnh" : "not resolved, one peak",
      }[m.say];
      out.push(tx("lab", CX - HALF, H - 8, (vi ? "khoảng cách " : "separation ") + sp + "″ = " + ra + " " + thR() + ": " +
        '<tspan class="a">' + verdict + "</tspan>", "start"));
      return out.join("");
    },
  };
})());
