<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Блок-схемы</title>
<style>
  body { font-family: Arial; margin: 20px; }
  .scheme { margin-bottom: 40px; }
  button { margin-bottom: 10px; padding: 6px 12px; cursor: pointer; }
  canvas { border: 1px solid #ccc; }
</style>
</head>
<body>

<h3>1. 100 случайных чисел [1; 10]</h3>
<button onclick="save('c1','flow1.png')">Скачать PNG</button><br>
<canvas id="c1" width="600" height="900"></canvas>

<h3>2. Матрица 5×5, сумма побочной диагонали</h3>
<button onclick="save('c2','flow2.png')">Скачать PNG</button><br>
<canvas id="c2" width="900" height="1100"></canvas>

<h3>3. Спираль 4×4</h3>
<button onclick="save('c3','flow3.png')">Скачать PNG</button><br>
<canvas id="c3" width="900" height="1300"></canvas>

<script>
const FONT = "14px Arial";

function ctxOf(id) {
  const c = document.getElementById(id);
  const x = c.getContext("2d");
  x.font = FONT;
  x.textAlign = "center";
  x.textBaseline = "middle";
  x.lineWidth = 1.5;
  return x;
}

function arrow(ctx, x1, y1, x2, y2) {
  ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2); ctx.stroke();
  const a = Math.atan2(y2-y1, x2-x1), L = 9;
  ctx.beginPath();
  ctx.moveTo(x2,y2);
  ctx.lineTo(x2 - L*Math.cos(a-0.4), y2 - L*Math.sin(a-0.4));
  ctx.lineTo(x2 - L*Math.cos(a+0.4), y2 - L*Math.sin(a+0.4));
  ctx.closePath(); ctx.fill();
}

function oval(ctx, cx, cy, w, h, text) {
  ctx.fillStyle = "#eef3ff";
  ctx.beginPath(); ctx.ellipse(cx, cy, w/2, h/2, 0, 0, 2*Math.PI);
  ctx.fill(); ctx.stroke();
  ctx.fillStyle = "#000"; ctx.fillText(text, cx, cy);
}

function rect(ctx, cx, cy, w, h, text) {
  ctx.fillStyle = "#fffbe6";
  ctx.fillRect(cx-w/2, cy-h/2, w, h);
  ctx.strokeRect(cx-w/2, cy-h/2, w, h);
  ctx.fillStyle = "#000";
  const lines = text.split("\n");
  lines.forEach((l,i)=> ctx.fillText(l, cx, cy + (i - (lines.length-1)/2)*17));
}

function diamond(ctx, cx, cy, w, h, text) {
  ctx.fillStyle = "#ffffff";
  ctx.beginPath();
  ctx.moveTo(cx, cy-h/2);
  ctx.lineTo(cx+w/2, cy);
  ctx.lineTo(cx, cy+h/2);
  ctx.lineTo(cx-w/2, cy);
  ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = "#000"; ctx.fillText(text, cx, cy);
}

function para(ctx, cx, cy, w, h, text) {
  ctx.fillStyle = "#eaffea";
  const s = 18;
  ctx.beginPath();
  ctx.moveTo(cx-w/2+s, cy-h/2);
  ctx.lineTo(cx+w/2, cy-h/2);
  ctx.lineTo(cx+w/2-s, cy+h/2);
  ctx.lineTo(cx-w/2, cy+h/2);
  ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = "#000"; ctx.fillText(text, cx, cy);
}

// ========== СХЕМА 1 ==========
(function draw1(){
  const c = ctxOf("c1");
  const cx = 300;

  oval(c, cx, 35, 140, 45, "НАЧАЛО");
  arrow(c, cx, 58, cx, 85);

  rect(c, cx, 110, 300, 50, "srand(time(0))\ncount[1..10] = 0");
  arrow(c, cx, 135, cx, 165);

  rect(c, cx, 185, 150, 40, "i = 0");
  arrow(c, cx, 205, cx, 235);

  diamond(c, cx, 270, 240, 70, "i < 100 ?");
  arrow(c, cx, 305, cx, 340);
  c.fillText("да", cx+40, 322);

  // выход "нет" вправо и вниз
  c.beginPath();
  c.moveTo(cx+120, 270);
  c.lineTo(500, 270);
  c.lineTo(500, 590);
  c.lineTo(cx, 590);
  c.stroke();
  c.fillText("нет", cx+165, 260);

  rect(c, cx, 360, 260, 40, "x = rand() % 10 + 1");
  arrow(c, cx, 380, cx, 410);

  rect(c, cx, 430, 180, 40, "count[x]++");
  arrow(c, cx, 450, cx, 480);

  rect(c, cx, 500, 140, 40, "i++");

  // возврат i++ на ромб
  c.beginPath();
  c.moveTo(cx-70, 500);
  c.lineTo(80, 500);
  c.lineTo(80, 270);
  c.lineTo(cx-120, 270);
  c.stroke();
  arrow(c, cx-122, 270, cx-120, 270);

  arrow(c, cx, 590, cx, 625);

  rect(c, cx, 650, 150, 40, "v = 1");
  arrow(c, cx, 670, cx, 700);

  diamond(c, cx, 735, 220, 70, "v <= 10 ?");
  arrow(c, cx, 770, cx, 800);
  c.fillText("да", cx+35, 788);

  // нет -> конец
  c.beginPath();
  c.moveTo(cx+110, 735);
  c.lineTo(520, 735);
  c.lineTo(520, 880);
  c.stroke();
  c.fillText("нет", cx+160, 727);

  para(c, cx, 830, 280, 50, "Вывод: v, count[v]");
  arrow(c, cx, 855, cx, 890);

  // v++ и возврат
  rect(c, cx, 910, 140, 40, "v++");
  c.beginPath();
  c.moveTo(cx-70, 910);
  c.lineTo(70, 910);
  c.lineTo(70, 735);
  c.lineTo(cx-110, 735);
  c.stroke();
  arrow(c, cx-112, 735, cx-110, 735);

  oval(c, 520, 930, 140, 45, "КОНЕЦ");
  arrow(c, 520, 880, 520, 907);
})();

// ========== СХЕМА 2 ==========
(function draw2(){
  const c = ctxOf("c2");
  const cx = 400;

  oval(c, cx, 35, 140, 45, "НАЧАЛО");
  arrow(c, cx, 58, cx, 85);

  rect(c, cx, 110, 320, 50, "srand(time(0))\nN = 5, sum = 0");
  arrow(c, cx, 135, cx, 165);

  rect(c, cx, 185, 150, 40, "i = 0");
  arrow(c, cx, 205, cx, 235);

  diamond(c, cx, 270, 220, 70, "i < N ?");
  arrow(c, cx, 305, cx, 340);
  c.fillText("да", cx+30, 322);

  // нет -> вниз к выводу sum
  c.beginPath();
  c.moveTo(cx+110, 270);
  c.lineTo(700, 270);
  c.lineTo(700, 1030);
  c.lineTo(cx+150, 1030);
  c.stroke();
  c.fillText("нет", cx+150, 260);

  rect(c, cx, 360, 150, 40, "j = 0");
  arrow(c, cx, 380, cx, 410);

  diamond(c, cx, 450, 220, 70, "j < N ?");
  arrow(c, cx, 485, cx, 520);
  c.fillText("да", cx+30, 502);

  // нет -> после внутреннего цикла
  c.beginPath();
  c.moveTo(cx+110, 450);
  c.lineTo(600, 450);
  c.lineTo(600, 870);
  c.stroke();
  c.fillText("нет", cx+150, 442);

  rect(c, cx, 545, 340, 50, "a[i][j] = rand() % 21 - 10\nВывод a[i][j]");
  arrow(c, cx, 570, cx, 600);

  diamond(c, cx, 640, 260, 70, "j == N-1-i ?");

  // нет -> в обход sum
  c.beginPath();
  c.moveTo(cx-130, 640);
  c.lineTo(130, 640);
  c.lineTo(130, 780);
  c.lineTo(cx-90, 780);
  c.stroke();
  c.fillText("нет", cx-160, 632);

  // да -> вниз
  arrow(c, cx, 675, cx, 705);
  c.fillText("да", cx+25, 690);

  rect(c, cx, 730, 240, 40, "sum += a[i][j]");
  arrow(c, cx, 750, cx, 780);

  rect(c, cx, 800, 140, 40, "j++");

  // возврат j++ на ромб j<N
  c.beginPath();
  c.moveTo(cx-70, 800);
  c.lineTo(90, 800);
  c.lineTo(90, 450);
  c.lineTo(cx-110, 450);
  c.stroke();
  arrow(c, cx-112, 450, cx-110, 450);

  // конец внутреннего цикла -> вывод endl
  para(c, 600, 900, 220, 50, "Вывод endl");
  arrow(c, 600, 870, 600, 875);

  rect(c, 600, 960, 140, 40, "i++");
  arrow(c, 600, 925, 600, 940);

  // возврат i++ на внешний ромб
  c.beginPath();
  c.moveTo(530, 960);
  c.lineTo(40, 960);
  c.lineTo(40, 270);
  c.lineTo(cx-110, 270);
  c.stroke();
  arrow(c, cx-112, 270, cx-110, 270);

  para(c, cx+100, 1030, 280, 50, "Вывод sum");
  arrow(c, cx+150, 1030, cx+150-1, 1030);

  oval(c, cx+230, 1090, 140, 45, "КОНЕЦ");
  arrow(c, cx+150, 1055, cx+190, 1075);
})();

// ========== СХЕМА 3 ==========
(function draw3(){
  const c = ctxOf("c3");
  const cx = 400;

  oval(c, cx, 30, 140, 45, "НАЧАЛО");
  arrow(c, cx, 53, cx, 80);

  rect(c, cx, 110, 360, 65, "N = 4\ntop=0, bottom=3\nleft=0, right=3, num=1");
  arrow(c, cx, 143, cx, 170);

  diamond(c, cx, 215, 260, 90, "top<=bottom И left<=right ?");
  arrow(c, cx, 260, cx, 295);
  c.fillText("да", cx+35, 278);

  // нет -> вывод матрицы
  c.beginPath();
  c.moveTo(cx+130, 215);
  c.lineTo(760, 215);
  c.lineTo(760, 1180);
  c.stroke();
  c.fillText("нет", cx+170, 205);

  // 1. верх
  rect(c, cx, 320, 150, 40, "j = left");
  arrow(c, cx, 340, cx, 370);

  diamond(c, cx, 410, 220, 70, "j <= right ?");
  arrow(c, cx, 445, cx, 480);
  c.fillText("да", cx+30, 462);

  c.beginPath();
  c.moveTo(cx+110, 410);
  c.lineTo(560, 410);
  c.lineTo(560, 520);
  c.lineTo(cx+150, 520);
  c.stroke();
  c.fillText("нет", cx+140, 402);

  rect(c, cx, 505, 280, 40, "a[top][j] = num++");
  arrow(c, cx, 525, cx, 555);

  rect(c, cx, 575, 140, 40, "j++");
  c.beginPath();
  c.moveTo(cx-70, 575);
  c.lineTo(150, 575);
  c.lineTo(150, 410);
  c.lineTo(cx-110, 410);
  c.stroke();
  arrow(c, cx-112, 410, cx-110, 410);

  // 2. право
  rect(c, cx, 640, 150, 40, "top++");
  arrow(c, cx, 660, cx, 690);

  rect(c, cx, 710, 150, 40, "i = top");
  arrow(c, cx, 730, cx, 760);

  diamond(c, cx, 800, 240, 70, "i <= bottom ?");
  arrow(c, cx, 835, cx, 870);
  c.fillText("да", cx+30, 852);

  c.beginPath();
  c.moveTo(cx+120, 800);
  c.lineTo(580, 800);
  c.lineTo(580, 910);
  c.lineTo(cx+160, 910);
  c.stroke();
  c.fillText("нет", cx+150, 792);

  rect(c, cx, 895, 300, 40, "a[i][right] = num++");
  arrow(c, cx, 915, cx, 945);

  rect(c, cx, 965, 140, 40, "i++");
  c.beginPath();
  c.moveTo(cx-70, 965);
  c.lineTo(120, 965);
  c.lineTo(120, 800);
  c.lineTo(cx-120, 800);
  c.stroke();
  arrow(c, cx-122, 800, cx-120, 800);

  // 3. низ и лево — кратко
  rect(c, cx, 1040, 150, 40, "right--");
  arrow(c, cx, 1060, cx, 1090);

  diamond(c, cx, 1130, 260, 70, "top <= bottom ?");
  arrow(c, cx, 1165, cx, 1195);
  c.fillText("да", cx+30, 1182);

  c.beginPath();
  c.moveTo(cx+130, 1130);
  c.lineTo(620, 1130);
  c.lineTo(620, 1240);
  c.lineTo(cx+160, 1240);
  c.stroke();
  c.fillText("нет", cx+160, 1122);

  para(c, cx, 1230, 280, 50, "низ: j=right..left, затем лево");
  arrow(c, cx, 1255, cx, 1280);

  // возврат к while
  c.beginPath();
  c.moveTo(cx-140, 1280);
  c.lineTo(50, 1280);
  c.lineTo(50, 215);
  c.lineTo(cx-130, 215);
  c.stroke();
  arrow(c, cx-132, 215, cx-130, 215);

  para(c, 760, 1210, 240, 50, "Вывод матрицы a");
  arrow(c, 760, 1180, 760, 1185);
})();

function save(id, name) {
  const c = document.getElementById(id);
  const a = document.createElement("a");
  a.download = name;
  a.href = c.toDataURL("image/png");
  a.click();
}
</script>
</body>
</html>