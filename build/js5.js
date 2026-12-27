/* part 5: simulations */
function simTable(rows) {
  var head = '<tr><th>' + esc(tr('output')) + '</th><th class="num">' + esc(tr('value')) + '</th><th>' + esc(tr('status')) + '</th></tr>';
  var body = rows.map(function (r) {
    var tag = r[2] === 'm' ? '<span class="tag m">' + esc(tr('measured')) + '</span>' : '<span class="tag p">' + esc(tr('projected')) + '</span>';
    return '<tr><td>' + r[0] + '</td><td class="num">' + r[1] + '</td><td>' + tag + '</td></tr>';
  }).join('');
  return '<div class="tblwrap"><table><thead>' + head + '</thead><tbody>' + body + '</tbody></table></div>';
}

/* ---------- 1. tennis knockout ---------- */
function tennisP(gap, a, b) { return 1 / (1 + Math.exp(-(a + b * Math.log(1 + Math.abs(gap))))); }
function runTennis() {
  var S = DATA.sim.tennis;
  var N = parseInt(document.getElementById('t-field').value, 10);
  var sims = parseInt(document.getElementById('t-sims').value, 10);
  var rnd = mulberry32(20191231);
  var champ = {}, upset = 0, games = 0;
  for (var s = 0; s < sims; s++) {
    var seeds = [];
    for (var i = 1; i <= N; i++) seeds.push(i);
    while (seeds.length > 1) {
      var nxt = [];
      for (var j = 0; j < seeds.length; j += 2) {
        var A = seeds[j], B = seeds[j + 1];
        var pA = tennisP(A - B, S.a, S.b);
        var winA = rnd() < pA;
        var w = winA ? A : B, l = winA ? B : A;
        if (w > l) upset++;
        games++;
        nxt.push(w);
      }
      seeds = nxt;
    }
    champ[seeds[0]] = (champ[seeds[0]] || 0) + 1;
  }
  var p1 = (champ[1] || 0) / sims, top4 = 0;
  for (var k = 1; k <= 4; k++) top4 += (champ[k] || 0);
  top4 = top4 / sims;
  var projUpset = upset / games;
  document.getElementById('t-out').innerHTML =
    '<div class="formula" dir="auto">P(better seed wins) = 1 / (1 + exp(-(a + b·ln(1 + |Δrank|))))\n' +
    'a = ' + fmt(S.a, 4) + '   b = ' + fmt(S.b, 4) + '   field = ' + N + '   draws = ' + fmt(sims) + '\n' +
    'example: Δrank = 8  →  P = 1/(1+exp(-(' + fmt(S.a, 4) + ' + ' + fmt(S.b, 4) + '·ln 9))) = ' + fmt(tennisP(8, S.a, S.b), 4) + '</div>' +
    simTable([
      [esc(tr('output')) === '' ? '' : (LANG === 'ar' ? 'احتمال فوز المصنّف الأول بالبطولة' : 'Probability seed 1 wins the title'), pct(p1, 1), 'p'],
      [LANG === 'ar' ? 'احتمال فوز أحد المصنّفين 1–4' : 'Probability one of seeds 1–4 wins', pct(top4, 1), 'p'],
      [LANG === 'ar' ? 'نسبة المفاجآت في المحاكاة' : 'Upset share in the simulation', pct(projUpset, 2), 'p'],
      [LANG === 'ar' ? 'نسبة المفاجآت في مباريات 2019' : 'Upset share in the 2019 matches', pct(S.measured_upset, 2), 'm'],
      [LANG === 'ar' ? 'حصة البطولات التي فاز بها مصنّف من 1–4 في 2019' : 'Share of 2019 titles won by a seed 1–4', S.measured_top4 === null ? '—' : pct(S.measured_top4, 1), 'm']
    ]) +
    '<div class="small" style="margin-top:8px"><b>' + esc(tr('reverse')) + ':</b> ' +
    (LANG === 'ar'
      ? 'لبلغ احتمال 70% للأفضل تصنيفاً: |Δrank| = (ln(0.7/0.3) − a) / b = ' + fmt((Math.log(0.7 / 0.3) - S.a) / S.b, 1) + ' مركزاً.'
      : 'For a 70% win probability for the better-ranked player: |Δrank| = (ln(0.7/0.3) − a) / b = ' + fmt((Math.log(0.7 / 0.3) - S.a) / S.b, 1) + ' ranking places.') +
    '<br>' + (LANG === 'ar'
      ? 'الافتراض: المجال مصنّف من 1 إلى N، أي أن كل اللاعبين الأعلى تصنيفاً مشاركون — وهذا أقوى من جدول بطولة 250 الحقيقي.'
      : 'Assumption: the draw is seeded 1..N, so every top player entered, which is a stronger field than a real 250-level event.') + '</div>';
}

/* ---------- 2. football season ---------- */
function runFootball() {
  var S = DATA.sim.football;
  var seasons = parseInt(document.getElementById('f-seasons').value, 10);
  var spread = parseFloat(document.getElementById('f-spread').value);
  var rnd = mulberry32(20210522);
  var teams = S.teams, pts = [], hw = 0, games = 0, goals = 0;
  for (var s = 0; s < seasons; s++) {
    var strength = [];
    for (var i = 0; i < teams; i++) strength.push(Math.exp((rnd() + rnd() + rnd() - 1.5) * spread));
    var table = new Array(teams).fill(0);
    for (var a = 0; a < teams; a++) {
      for (var b = 0; b < teams; b++) {
        if (a === b) continue;
        var gh = poisson(rnd, S.home * strength[a]);
        var ga = poisson(rnd, S.away * strength[b]);
        goals += gh + ga; games++;
        if (gh > ga) { table[a] += 3; hw++; } else if (gh === ga) { table[a] += 1; table[b] += 1; } else { table[b] += 3; }
      }
    }
    pts.push(Math.max.apply(null, table));
  }
  var avgChamp = pts.reduce(function (x, y) { return x + y; }, 0) / seasons;
  var target = parseFloat(document.getElementById('f-target').value);
  var need = S.home + S.away === 0 ? 0 : (S.home + S.away) * (target / avgChamp);
  document.getElementById('f-out').innerHTML =
    '<div class="formula" dir="auto">goals_home ~ Poisson(home_rate × strength_home)\ngoals_away ~ Poisson(away_rate × strength_away)\n' +
    'home_rate = ' + fmt(S.home, 3) + '   away_rate = ' + fmt(S.away, 3) + '   teams = ' + teams + '   seasons = ' + fmt(seasons) + '   spread = ' + fmt(spread, 2) + '</div>' +
    simTable([
      [LANG === 'ar' ? 'متوسط نقاط البطل' : 'Mean champion points', fmt(avgChamp, 1), 'p'],
      [LANG === 'ar' ? 'نقاط البطل في 2021/22' : 'Champion points in 2021/22', fmt(S.measured_champion_points, 0), 'm'],
      [LANG === 'ar' ? 'نسبة فوز الأرض في المحاكاة' : 'Home-win share in the simulation', pct(hw / games, 2), 'p'],
      [LANG === 'ar' ? 'نسبة فوز الأرض في 2021/22' : 'Home-win share in 2021/22', pct(S.measured_hw, 2), 'm'],
      [LANG === 'ar' ? 'الأهداف لكل مباراة في المحاكاة' : 'Goals per match in the simulation', fmt(goals / games, 3), 'p'],
      [LANG === 'ar' ? 'الأهداف لكل مباراة في 2021/22' : 'Goals per match in 2021/22', fmt(S.measured_gpg, 3), 'm']
    ]) +
    '<div class="small" style="margin-top:8px"><b>' + esc(tr('reverse')) + ':</b> ' +
    (LANG === 'ar'
      ? 'لبلوغ ' + fmt(target, 0) + ' نقطة: معدل أهداف مطلوب = (home_rate + away_rate) × ' + fmt(target, 0) + ' ÷ ' + fmt(avgChamp, 1) + ' = ' + fmt(need, 3) + ' هدف لكل مباراة (تقريب خطي معلن).'
      : 'To reach ' + fmt(target, 0) + ' points: required goal rate = (home_rate + away_rate) × ' + fmt(target, 0) + ' ÷ ' + fmt(avgChamp, 1) + ' = ' + fmt(need, 3) + ' goals per match (a stated linear approximation).') +
    '<br>' + (LANG === 'ar'
      ? 'الافتراض: كل الأندية متقاربة القوة بدرجة يحددها مؤشر «تشوّش القوة»؛ وزيادته ترفع نقاط البطل. المعدلات من الدرجة الأولى موسم 2021/22.'
      : 'Assumption: clubs differ in strength by the spread set above; raising it raises the champion’s points. The rates come from tier 1 of 2021/22.') + '</div>';
}

/* ---------- 3. basketball scoring ---------- */
function runNBA() {
  var S = DATA.sim.nba;
  var threePct = parseFloat(document.getElementById('n-3p').value);
  var threePA = parseFloat(document.getElementById('n-3pa').value);
  var target = parseFloat(document.getElementById('n-target').value);
  var twoPA = S.fga - S.fg3a;
  var twoPct = (S.fg * S.fga - S.fg3 * S.fg3a) / (S.fga - S.fg3a);
  var two = twoPA * twoPct * 2, three = threePA * threePct * 3, ft = S.ft;
  var ppg = two + three + ft;
  var need3 = (target - two - ft) / (3 * threePA);
  document.getElementById('n-out').innerHTML =
    '<div class="formula" dir="auto">points = 2 × (FGA − 3PA) × 2P% + 3 × 3PA × 3P% + FT\n' +
    '2 × (' + fmt(S.fga, 1) + ' − ' + fmt(threePA, 1) + ') × ' + fmt(twoPct, 4) + ' + 3 × ' + fmt(threePA, 1) + ' × ' + fmt(threePct, 4) + ' + ' + fmt(ft, 1) + ' = ' + fmt(ppg, 2) + '</div>' +
    simTable([
      [LANG === 'ar' ? 'النقاط لكل مباراة (متوقعة)' : 'Points per game (model)', fmt(ppg, 2), 'p'],
      [LANG === 'ar' ? 'النقاط لكل مباراة في 2015/16' : 'Points per game in 2015/16', fmt(S.measured_ppg, 2), 'm'],
      [LANG === 'ar' ? 'دقة الثلاث في 2015/16' : 'Three-point accuracy in 2015/16', pct(S.measured_3p_pct, 2), 'm'],
      [LANG === 'ar' ? 'دقة التسديد من نقطتين في 2015/16' : 'Two-point accuracy in 2015/16', pct(twoPct, 2), 'm'],
      [LANG === 'ar' ? 'نقاط الخصم في 2015/16' : 'Opponent points in 2015/16', fmt(S.measured_opp, 2), 'm']
    ]) +
    '<div class="small" style="margin-top:8px"><b>' + esc(tr('reverse')) + ':</b> ' +
    (LANG === 'ar'
      ? 'لبلوغ ' + fmt(target, 0) + ' نقطة: 3P% = (' + fmt(target, 0) + ' − ' + fmt(two, 1) + ' − ' + fmt(ft, 1) + ') ÷ (3 × ' + fmt(threePA, 1) + ') = ' + pct(need3, 2) + '.'
      : 'To reach ' + fmt(target, 0) + ' points: 3P% = (' + fmt(target, 0) + ' − ' + fmt(two, 1) + ' − ' + fmt(ft, 1) + ') ÷ (3 × ' + fmt(threePA, 1) + ') = ' + pct(need3, 2) + '.') + '</div>';
}

/* ---------- 4. golf cut ---------- */
function normalCdf(z) {
  var t = 1 / (1 + 0.2316419 * Math.abs(z));
  var d = 0.3989423 * Math.exp(-z * z / 2);
  var p = d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
  return z > 0 ? 1 - p : p;
}
function binomAtMost(k, n, p) {
  if (p <= 0) return 1;
  if (p >= 1) return k >= n ? 1 : 0;
  var sum = 0, term = Math.pow(1 - p, n);
  for (var i = 0; i <= k; i++) {
    if (i > 0) term = term * (n - i + 1) / i * p / (1 - p);
    sum += term;
  }
  return Math.min(1, sum);
}
function runPGA() {
  var S = DATA.sim.pga;
  var field = parseInt(document.getElementById('p-field').value, 10);
  var cut = parseInt(document.getElementById('p-cut').value, 10);
  var target = parseFloat(document.getElementById('p-target').value);
  var wantP = parseFloat(document.getElementById('p-prob').value);
  var cutLine = S.mean + S.sd * (function () {
    var lo = -6, hi = 6;
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2;
      if ((1 - normalCdf(mid)) * field > cut) hi = mid; else lo = mid;
    }
    return lo;
  })();
  var pCut = binomAtMost(cut - 1, field - 1, normalCdf((target - S.mean) / S.sd));
  var need = S.mean + S.sd * (function () {
    var lo = -6, hi = 6;
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2;
      if (binomAtMost(cut - 1, field - 1, normalCdf(mid)) < wantP) lo = mid; else hi = mid;
    }
    return hi;
  })();
  document.getElementById('p-out').innerHTML =
    '<div class="formula" dir="auto">cut line = mean + sd × z, with z chosen so that field × (1 − Φ(z)) = cut\n' +
    fmt(S.mean, 2) + ' + ' + fmt(S.sd, 2) + ' × ' + fmt((cutLine - S.mean) / S.sd, 3) + ' = ' + fmt(cutLine, 2) + ' to par\n' +
    'P(make cut | score s) = P(Binomial(' + (field - 1) + ', Φ((s − ' + fmt(S.mean, 2) + ')/' + fmt(S.sd, 2) + ')) ≤ ' + (cut - 1) + ')</div>' +
    simTable([
      [LANG === 'ar' ? 'خط التصفية المتوقع' : 'Projected cut line (to par)', fmt(cutLine, 2), 'p'],
      [LANG === 'ar' ? 'احتمال تجاوز التصفية بنتيجة ' + fmt(target, 1) : 'Probability of making the cut with a score of ' + fmt(target, 1), pct(pCut, 1), 'p'],
      [LANG === 'ar' ? 'نسبة من تجاوزوا التصفية في الملف' : 'Share who made the cut in the file', pct(S.cut_rate, 2), 'm'],
      [LANG === 'ar' ? 'متوسط النتيجة مقابل البار في الملف' : 'Mean score to par in the file', fmt(S.mean, 2), 'm'],
      [LANG === 'ar' ? 'الانحراف المعياري في الملف' : 'Standard deviation in the file', fmt(S.sd, 2), 'm']
    ]) +
    '<div class="small" style="margin-top:8px"><b>' + esc(tr('reverse')) + ':</b> ' +
    (LANG === 'ar'
      ? 'لبلوغ احتمال ' + pct(wantP, 0) + ': النتيجة المطلوبة = ' + fmt(need, 2) + ' مقابل البار (بمجال ' + field + ' وتصفية ' + cut + ').'
      : 'For a ' + pct(wantP, 0) + ' chance of making the cut: required score = ' + fmt(need, 2) + ' to par (field ' + field + ', cut ' + cut + ').') + '</div>';
}
function renderSim() { runTennis(); runFootball(); runNBA(); runPGA(); }
