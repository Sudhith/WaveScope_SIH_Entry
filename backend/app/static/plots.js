/*
 * WaveScope offline chart renderer.
 *
 * Replaces the previously CDN-loaded charting library. The dashboard is
 * required to run on an air-gapped government workstation, so no page may
 * depend on a network fetch to render its evidence. This draws the four
 * forensic plots (PSD, time domain, waterfall, constellation) with the
 * Canvas API and nothing else.
 *
 * Public API:
 *   WSPlots.line(containerOrId, series, opts)
 *   WSPlots.heatmap(containerOrId, opts)
 *   WSPlots.scatter(containerOrId, opts)
 *
 * series: [{ x: [...], y: [...], color: '#00ff88', width: 1.2, fill: true,
 *            name: 'PSD', dashed: false }]
 */
(function (global) {
  'use strict';

  var THEME = {
    bg: '#0c1420',
    grid: '#1b2a40',
    axis: '#8492a6',
    label: '#8492a6',
    font: '10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'
  };
  var PAD = { l: 54, r: 16, t: 14, b: 36 };

  // Redraw registry so charts survive container resizes.
  var registry = [];
  var resizeTimer = null;

  function el(target) {
    return typeof target === 'string' ? document.getElementById(target) : target;
  }

  function niceTicks(min, max, count) {
    if (!isFinite(min) || !isFinite(max)) { return [0]; }
    if (min === max) { return [min]; }
    var span = max - min;
    var rough = span / Math.max(1, count);
    var step = Math.pow(10, Math.floor(Math.log10(rough)));
    var err = rough / step;
    if (err >= 7.5) { step *= 10; }
    else if (err >= 3.5) { step *= 5; }
    else if (err >= 1.5) { step *= 2; }
    var ticks = [];
    for (var v = Math.ceil(min / step) * step; v <= max + step * 1e-6; v += step) {
      ticks.push(Math.abs(v) < step * 1e-6 ? 0 : v);
    }
    if (ticks.length > 40) { ticks = ticks.filter(function (_, i) { return i % 2 === 0; }); }
    return ticks;
  }

  // One shared precision per axis, derived from the tick step, so labels read
  // consistently (-1000 / -500 / 0 rather than -1000 / -500.0).
  function tickText(v, step) {
    if (v === 0) { return '0'; }
    if (Math.abs(v) >= 1e6) { return v.toExponential(1); }
    var dec = 0;
    if (step && step < 1) {
      dec = Math.min(5, Math.ceil(-Math.log10(step)));
    }
    return v.toFixed(dec);
  }

  function tickStep(ticks) {
    if (!ticks || ticks.length < 2) { return 1; }
    return Math.abs(ticks[1] - ticks[0]) || 1;
  }

  function range(values) {
    var lo = Infinity, hi = -Infinity;
    for (var i = 0; i < values.length; i++) {
      var v = values[i];
      if (v === null || v === undefined || !isFinite(v)) { continue; }
      if (v < lo) { lo = v; }
      if (v > hi) { hi = v; }
    }
    if (!isFinite(lo) || !isFinite(hi)) { return [0, 1]; }
    if (lo === hi) { return [lo - 0.5, hi + 0.5]; }
    return [lo, hi];
  }

  function padRange(r, frac) {
    var span = r[1] - r[0];
    return [r[0] - span * frac, r[1] + span * frac];
  }

  function makeCanvas(container) {
    container.innerHTML = '';
    var wrap = document.createElement('div');
    wrap.style.position = 'relative';
    wrap.style.width = '100%';
    wrap.style.height = '100%';
    var canvas = document.createElement('canvas');
    canvas.style.display = 'block';
    canvas.style.width = '100%';
    canvas.style.height = '100%';
    wrap.appendChild(canvas);
    container.appendChild(wrap);
    return canvas;
  }

  function sizeCanvas(canvas, container) {
    var w = container.clientWidth || container.offsetWidth || 480;
    var h = container.clientHeight || container.offsetHeight || 220;
    if (h < 40) { h = 220; canvas.parentNode.parentNode.style.height = '220px'; }
    var dpr = window.devicePixelRatio || 1;
    canvas.width = Math.max(1, Math.round(w * dpr));
    canvas.height = Math.max(1, Math.round(h * dpr));
    var ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx: ctx, w: w, h: h };
  }

  function drawFrame(ctx, w, h, xr, yr, opts) {
    var o = opts || {};
    ctx.fillStyle = THEME.bg;
    ctx.fillRect(0, 0, w, h);

    var px = PAD.l, py = PAD.t;
    var pw = Math.max(10, w - PAD.l - PAD.r);
    var ph = Math.max(10, h - PAD.t - PAD.b);

    ctx.font = THEME.font;
    ctx.strokeStyle = THEME.grid;
    ctx.fillStyle = THEME.label;
    ctx.lineWidth = 1;

    var xt = niceTicks(xr[0], xr[1], o.xTicks || 5);
    var yt = niceTicks(yr[0], yr[1], o.yTicks || 4);
    var xStep = tickStep(xt), yStep = tickStep(yt);

    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    xt.forEach(function (v) {
      var x = px + (v - xr[0]) / (xr[1] - xr[0]) * pw;
      if (x < px - 1 || x > px + pw + 1) { return; }
      ctx.beginPath();
      ctx.moveTo(x, py);
      ctx.lineTo(x, py + ph);
      ctx.stroke();
      ctx.fillText(tickText(v, xStep), x, py + ph + 5);
    });

    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    yt.forEach(function (v) {
      var y = py + ph - (v - yr[0]) / (yr[1] - yr[0]) * ph;
      if (y < py - 1 || y > py + ph + 1) { return; }
      ctx.beginPath();
      ctx.moveTo(px, y);
      ctx.lineTo(px + pw, y);
      ctx.stroke();
      ctx.fillText(tickText(v, yStep), px - 6, y);
    });

    ctx.strokeStyle = THEME.axis;
    ctx.beginPath();
    ctx.moveTo(px, py);
    ctx.lineTo(px, py + ph);
    ctx.lineTo(px + pw, py + ph);
    ctx.stroke();

    if (o.xLabel) {
      ctx.textAlign = 'center';
      ctx.textBaseline = 'bottom';
      ctx.fillText(o.xLabel, px + pw / 2, h - 1);
    }
    if (o.yLabel) {
      ctx.save();
      ctx.translate(11, py + ph / 2);
      ctx.rotate(-Math.PI / 2);
      ctx.textAlign = 'center';
      ctx.textBaseline = 'bottom';
      ctx.fillText(o.yLabel, 0, 0);
      ctx.restore();
    }
    return { px: px, py: py, pw: pw, ph: ph };
  }

  function toScreen(box, xr, yr, x, y) {
    return [
      box.px + (x - xr[0]) / (xr[1] - xr[0]) * box.pw,
      box.py + box.ph - (y - yr[0]) / (yr[1] - yr[0]) * box.ph
    ];
  }

  function drawLegend(ctx, series, box, w) {
    var named = series.filter(function (s) { return s.name; });
    if (!named.length) { return; }
    ctx.font = THEME.font;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    var x = box.px + 6, y = box.py + 7;
    named.forEach(function (s) {
      ctx.fillStyle = s.color;
      ctx.fillRect(x, y - 3, 9, 3);
      x += 13;
      ctx.fillStyle = THEME.label;
      ctx.fillText(s.name, x, y);
      x += ctx.measureText(s.name).width + 14;
    });
  }

  // ---------------------------------------------------------------- line

  function line(target, series, opts) {
    var container = el(target);
    if (!container) { return; }
    var o = opts || {};
    var canvas = makeCanvas(container);

    function render() {
      var c = sizeCanvas(canvas, container);
      var ctx = c.ctx, w = c.w, h = c.h;
      var xr = range(series[0].x);
      var yr = range(series[0].y);
      series.forEach(function (s) {
        var r = range(s.y);
        if (r[0] < yr[0]) { yr[0] = r[0]; }
        if (r[1] > yr[1]) { yr[1] = r[1]; }
      });
      if (o.yMin !== undefined) { yr[0] = o.yMin; }
      if (o.yMax !== undefined) { yr[1] = o.yMax; }
      yr = padRange(yr, 0.06);
      var box = drawFrame(ctx, w, h, xr, yr, o);

      ctx.save();
      ctx.beginPath();
      ctx.rect(box.px, box.py, box.pw, box.ph);
      ctx.clip();

      series.forEach(function (s) {
        var n = s.x.length;
        if (n < 2) { return; }
        ctx.beginPath();
        for (var i = 0; i < n; i++) {
          var p = toScreen(box, xr, yr, s.x[i], s.y[i]);
          if (i === 0) { ctx.moveTo(p[0], p[1]); } else { ctx.lineTo(p[0], p[1]); }
        }
        if (s.fill) {
          ctx.lineTo(box.px + box.pw, box.py + box.ph);
          ctx.lineTo(box.px, box.py + box.ph);
          ctx.closePath();
          ctx.fillStyle = s.fillColor || 'rgba(0,255,136,0.07)';
          ctx.fill();
          ctx.beginPath();
          for (var j = 0; j < n; j++) {
            var q = toScreen(box, xr, yr, s.x[j], s.y[j]);
            if (j === 0) { ctx.moveTo(q[0], q[1]); } else { ctx.lineTo(q[0], q[1]); }
          }
        }
        ctx.strokeStyle = s.color || '#00ff88';
        ctx.lineWidth = s.width || 1.2;
        if (s.dashed) { ctx.setLineDash([4, 3]); } else { ctx.setLineDash([]); }
        ctx.stroke();
        ctx.setLineDash([]);
      });
      ctx.restore();
      drawLegend(ctx, series, box, w);
    }

    render();
    registry.push(render);
  }

  // ------------------------------------------------------------- heatmap

  var RAMP = [
    [0.00, [9, 14, 23]],
    [0.20, [0, 17, 51]],
    [0.40, [0, 51, 136]],
    [0.60, [0, 102, 204]],
    [0.80, [0, 170, 255]],
    [1.00, [255, 255, 255]]
  ];

  function rampColor(t) {
    if (t <= 0) { t = 0; }
    if (t >= 1) { t = 1; }
    for (var i = 1; i < RAMP.length; i++) {
      if (t <= RAMP[i][0]) {
        var a = RAMP[i - 1], b = RAMP[i];
        var f = (t - a[0]) / (b[0] - a[0] || 1);
        return [
          Math.round(a[1][0] + (b[1][0] - a[1][0]) * f),
          Math.round(a[1][1] + (b[1][1] - a[1][1]) * f),
          Math.round(a[1][2] + (b[1][2] - a[1][2]) * f)
        ];
      }
    }
    return RAMP[RAMP.length - 1][1];
  }

  function heatmap(target, opts) {
    var container = el(target);
    if (!container || !opts || !opts.z || !opts.z.length) { return; }
    var canvas = makeCanvas(container);
    var z = opts.z;                    // [nFreq][nTime]
    var nFreq = z.length;
    var nTime = z[0] ? z[0].length : 0;
    var zmin = opts.zmin, zmax = opts.zmax;
    if (zmax === undefined || zmin === undefined || !(zmax > zmin)) {
      var lo = Infinity, hi = -Infinity;
      for (var f = 0; f < nFreq; f++) {
        for (var t = 0; t < nTime; t++) {
          var v = z[f][t];
          if (v < lo) { lo = v; }
          if (v > hi) { hi = v; }
        }
      }
      zmin = lo; zmax = hi;
    }
    var span = (zmax - zmin) || 1;

    // Build the raster once; it is reused on every resize.
    var raster = document.createElement('canvas');
    raster.width = Math.max(1, nTime);
    raster.height = Math.max(1, nFreq);
    var rctx = raster.getContext('2d');
    var img = rctx.createImageData(raster.width, raster.height);
    for (var ft = 0; ft < nFreq; ft++) {
      for (var tt = 0; tt < nTime; tt++) {
        var c = rampColor((z[ft][tt] - zmin) / span);
        var idx = ((nFreq - 1 - ft) * raster.width + tt) * 4;
        img.data[idx] = c[0];
        img.data[idx + 1] = c[1];
        img.data[idx + 2] = c[2];
        img.data[idx + 3] = 255;
      }
    }
    rctx.putImageData(img, 0, 0);

    function render() {
      var c = sizeCanvas(canvas, container);
      var ctx = c.ctx, w = c.w, h = c.h;
      var xr = [0, nTime - 1];
      var yr = [0, nFreq - 1];
      var box = drawFrame(ctx, w, h, [0, 1], [0, 1], { xTicks: 0, yTicks: 0 });
      ctx.imageSmoothingEnabled = true;
      ctx.save();
      ctx.beginPath();
      ctx.rect(box.px, box.py, box.pw, box.ph);
      ctx.clip();
      ctx.drawImage(raster, box.px, box.py, box.pw, box.ph);
      ctx.restore();

      // Overlay real frequency/time axis labels.
      ctx.font = THEME.font;
      ctx.fillStyle = THEME.label;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      var xl = opts.xLabels || [];
      ctx.fillText('0', box.px, box.py + box.ph + 5);
      ctx.fillText(((opts.xEndLabel) || (xl.length ? xl[xl.length - 1] : '')), box.px + box.pw, box.py + box.ph + 5);
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      ctx.fillText(String(opts.yEndLabel || ''), box.px - 6, box.py);
      ctx.fillText('0', box.px - 6, box.py + box.ph);
      if (opts.xLabel) {
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText(opts.xLabel, box.px + box.pw / 2, h - 1);
      }
      if (opts.yLabel) {
        ctx.save();
        ctx.translate(11, box.py + box.ph / 2);
        ctx.rotate(-Math.PI / 2);
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText(opts.yLabel, 0, 0);
        ctx.restore();
      }
    }

    render();
    registry.push(render);
  }

  // ------------------------------------------------------------- scatter

  function scatter(target, opts) {
    var container = el(target);
    if (!container || !opts) { return; }
    var canvas = makeCanvas(container);
    var xs = opts.x || [], ys = opts.y || [];

    function render() {
      var c = sizeCanvas(canvas, container);
      var ctx = c.ctx, w = c.w, h = c.h;
      var xr = padRange(range(xs), 0.06);
      var yr = padRange(range(ys), 0.06);
      var axr = [-Math.max(Math.abs(xr[0]), Math.abs(xr[1])), Math.max(Math.abs(xr[0]), Math.abs(xr[1]))];
      var ayr = [-Math.max(Math.abs(yr[0]), Math.abs(yr[1])), Math.max(Math.abs(yr[0]), Math.abs(yr[1]))];
      var box = drawFrame(ctx, w, h, axr, ayr, {
        xLabel: opts.xLabel, yLabel: opts.yLabel, xTicks: 5, yTicks: 4
      });

      // Zero axes for constellation reading.
      ctx.save();
      ctx.beginPath();
      ctx.rect(box.px, box.py, box.pw, box.ph);
      ctx.clip();
      ctx.strokeStyle = '#334455';
      ctx.lineWidth = 1;
      var zero = toScreen(box, axr, ayr, 0, 0);
      ctx.beginPath();
      ctx.moveTo(box.px, zero[1]);
      ctx.lineTo(box.px + box.pw, zero[1]);
      ctx.moveTo(zero[0], box.py);
      ctx.lineTo(zero[0], box.py + box.ph);
      ctx.stroke();

      ctx.fillStyle = opts.color || '#00d2ff';
      ctx.globalAlpha = 0.5;
      var r = opts.size || 1.6;
      for (var i = 0; i < xs.length; i++) {
        var p = toScreen(box, axr, ayr, xs[i], ys[i]);
        ctx.beginPath();
        ctx.arc(p[0], p[1], r, 0, 6.28318);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
      ctx.restore();
      if (opts.name) {
        ctx.font = THEME.font;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillStyle = opts.color || '#00d2ff';
        ctx.fillRect(box.px + 6, box.py + 4, 9, 3);
        ctx.fillStyle = THEME.label;
        ctx.fillText(opts.name, box.px + 19, box.py + 7);
      }
    }

    render();
    registry.push(render);
  }

  function redrawAll() {
    registry.forEach(function (fn) {
      try { fn(); } catch (e) { /* one bad chart must not blank the others */ }
    });
  }

  window.addEventListener('resize', function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(redrawAll, 120);
  });

  global.WSPlots = { line: line, heatmap: heatmap, scatter: scatter, redraw: redrawAll };
})(window);
