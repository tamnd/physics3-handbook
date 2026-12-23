---
title: Bài tập
source: content/B1-physics-of-everyday-things/10-colour-and-light/exercises.md
source_hash: "c1bbdc3e"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Trừ khi bài nói khác, hãy lấy chiết suất của nước là $n = 1{,}333$ và của không khí là 1. Hãy lấy độ sâu quang học của không khí sạch từ @eq:col-tau.

## Ánh sáng và màu sắc

::: exercise exr:col-octave (Chưa tới một quãng tám) {level=1 kind=computation}
(a) Hãy dùng @eq:col-frequency để tìm tần số của ánh sáng tím ở $\qty{400}{nm}$ và của ánh sáng đỏ ở $\qty{700}{nm}$. (b) Hãy tìm tỉ số của chúng. (c) Tai nghe được khoảng mười quãng tám, từ $\qty{20}{Hz}$ tới $\qty{20}{kHz}$. Mắt nhìn thấy bao nhiêu quãng tám, nếu dải của nó kéo dài từ $\qty{380}{nm}$ tới $\qty{750}{nm}$?
:::

::: exercise exr:col-sun-data (Ánh nắng trên mặt đất) {level=2 kind=data}
Hãy dùng bản trích `g173.csv` của bộ dữ liệu `solar-g173` [@astm2003]. (a) Hãy đọc ánh sáng phía trên khí quyển, ở cột `etr_W_m2_nm`, tại $\qty{450}{nm}$ và tại $\qty{700}{nm}$. (b) Hãy đọc ánh sáng toàn phần trên mặt đất ở cùng hai bước sóng đó, và tìm phần của mỗi bước sóng tới được mặt đất. (c) Màu nào mất nhiều hơn trên đường đi xuống, và hiệu ứng nào của @sec:col-scattering giải thích điều đó? (d) Ở $\qty{761}{nm}$ mặt đất nhận 0,154 so với 1,249 phía trên khí quyển. Đó là bao nhiêu phần, và vì sao nó nhỏ hơn nhiều so với ở $\qty{700}{nm}$?
:::

::: exercise exr:col-cone-mix (Cam hay lục) {level=2 kind=data}
Bộ dữ liệu `cone-fundamentals` cho, với ánh sáng $\qty{600}{nm}$, các đáp ứng L 0,834; M 0,334 và S gần bằng 0. Với ánh sáng $\qty{520}{nm}$ nó cho L 0,629; M 0,817 và S 0,029. (a) Với mỗi ánh sáng, hãy tìm tỉ số giữa đáp ứng L và đáp ứng M. (b) Ánh sáng nào trông màu cam và ánh sáng nào trông màu lục? Hãy nêu một lí do từ @fig:col-cones. (c) Đáp ứng S của ánh sáng lục có đủ lớn để làm nó trông màu lam không? Hãy so sánh với đáp ứng S ở $\qty{450}{nm}$, bằng 0,955.
:::

## Trời xanh và hoàng hôn đỏ

::: exercise exr:col-violet (Vì sao không phải màu tím) {level=2 kind=computation}
(a) Không khí tán xạ ánh sáng tím ở $\qty{400}{nm}$ mạnh hơn ánh sáng lam ở $\qty{450}{nm}$ theo thừa số nào? (b) Lấy trung bình trên $\qty{5}{nm}$, Mặt Trời gửi tới 1,54 đơn vị ánh sáng tím ở $\qty{400}{nm}$ và 2,06 đơn vị ánh sáng lam ở $\qty{450}{nm}$, tính bằng $\mathrm{W/(m^2\,nm)}$. Hãy tìm tỉ số giữa ánh sáng tím bị tán xạ và ánh sáng lam bị tán xạ. (c) Hãy nêu hai lí do khiến bầu trời trông màu lam chứ không phải màu tím.
:::

::: exercise exr:col-air-mass (Khối khí quyển của một Trái Đất tròn) {level=3 kind=derivation}
@fig:col-exr-shell vẽ Trái Đất, bán kính $R$, dưới một lớp vỏ không khí có độ cao $H$. Một tia sáng tới người quan sát ở $A$ dưới góc $z$ tính từ điểm ngay trên đầu. Nó đi vào lớp vỏ ở $B$, cách $A$ một khoảng $s$. (a) Hãy dùng tam giác $OAB$, với tâm $O$ của Trái Đất, để chứng tỏ rằng $(R + H)^2 = R^2 + s^2 + 2Rs\cos z$. (b) Hãy giải tìm $s$, và suy ra @eq:col-air-mass cho $m = s/H$. (c) Hãy chứng tỏ rằng với $R \gg H$ và Mặt Trời ở cao hẳn trên chân trời, $m$ gần bằng $1/\cos z$. (d) Hãy tìm $m$ ở $z = \qty{85}{°}$ với $R/H = 796$, và so sánh với $1/\cos z$.
:::

::: figure fig:col-exr-shell {fig=b1-10-exr-shell width=0.7}
Trái Đất, một đường tròn tâm $O$ bán kính $R$, dưới một lớp vỏ không khí có độ cao $H$, vẽ dày hơn nhiều so với tỉ lệ thật. Một tia từ Mặt Trời đi vào lớp vỏ ở $B$ và tới người quan sát ở $A$ sau quãng đường $s$. Nó hợp với đường $OA$ kéo dài lên trên một góc $z$.
:::

::: exercise exr:col-low-sun (Mặt Trời cao năm độ) {level=2 kind=computation}
Mặt Trời ở cao $\qty{5}{°}$ trên chân trời, tại $z = \qty{85}{°}$. Mô hình của @eq:col-air-mass cho $m = 10{,}66$. (a) Hãy tìm phần ánh sáng lam ở $\qty{450}{nm}$ và phần ánh sáng đỏ ở $\qty{700}{nm}$ tới được mặt đất. (b) So với ánh sáng rời Mặt Trời, giờ ánh sáng đỏ trội hơn ánh sáng lam theo thừa số nào? (c) Mặt Trời trông có màu gì?
:::

::: exercise exr:col-airliner (Bầu trời nhìn từ máy bay chở khách) {level=1 kind=estimation}
Một máy bay chở khách bay ở độ cao $\qty{11}{km}$, nơi khoảng một phần tư không khí của Trái Đất nằm phía trên nó. (a) Hãy ước lượng độ sâu quang học của không khí phía trên nó ở $\qty{450}{nm}$. (b) Bầu trời phía trên máy bay tán xạ ánh sáng nhiều hơn hay ít hơn bao nhiêu so với bầu trời nhìn từ mặt đất? (c) Nhìn từ cửa sổ, bầu trời trông màu lam sáng hơn hay tối hơn?
:::

::: exercise exr:col-sunglasses (Kính râm phân cực) {level=1 kind=computation}
Hãy dùng mô hình của @fig:col-polar, $P = \sin^2\gamma/(1 + \cos^2\gamma)$. (a) Hãy tìm $P$ ở $\gamma = \qty{30}{°}$, $\qty{60}{°}$ và $\qty{90}{°}$ tính từ Mặt Trời. (b) Ở đâu trên bầu trời kính râm phân cực làm tối màu lam nhiều nhất? (c) Vì sao bầu trời đo được chỉ đạt khoảng 0,66?
:::

## Ánh sáng bị bẻ cong trong nước

::: exercise exr:col-pool (Độ sâu của bể bơi) {level=1 kind=computation}
Nhìn thẳng từ trên xuống, đáy một bể bơi có vẻ ở $\qty{1.2}{m}$ dưới mặt nước. (a) Hãy dùng @eq:rfr-apparent-depth để tìm độ sâu thật. (b) Một đứa trẻ cao $\qty{1.4}{m}$. Đứa trẻ có thể đứng ở đó mà đầu vẫn ở trên mặt nước không?
:::

::: exercise exr:col-fish (Con cá nhìn thấy gì) {level=2 kind=computation}
Một con cá nằm yên ở $\qty{1.0}{m}$ dưới mặt phẳng của một cái ao, như trên @fig:col-exr-fish. Một con chim đậu trên cành cây, và ánh sáng từ nó gặp mặt nước ở góc $\qty{60}{°}$ so với pháp tuyến. (a) Ánh sáng tiếp tục đi trong nước ở góc bao nhiêu so với pháp tuyến? (b) Con cá thấy con chim ở cao bao nhiêu trên chân trời? (c) Bán kính của ô cửa tròn trên mặt nước, qua đó con cá thấy cả bầu trời, là bao nhiêu?
:::

::: figure fig:col-exr-fish {fig=b1-10-exr-fish width=0.7}
Một con cá ở $\qty{1.0}{m}$ dưới một mặt nước phẳng. Một tia từ con chim trên cây gặp mặt nước ở góc $\qty{60}{°}$ so với pháp tuyến. Nó bị bẻ về phía pháp tuyến trên đường tới con cá. Đường đứt nét cho thấy chỗ con cá nhìn thấy con chim.
:::

::: exercise exr:col-prism-data (Hai vạch qua một lăng kính) {level=2 kind=data}
Hãy dùng bản trích `indices.csv` của bộ dữ liệu `refractive-index` [@polyanskiy2024]. (a) Hãy đọc chiết suất của thủy tinh BK7 ở $\qty{486.1}{nm}$ (lam) và $\qty{656.3}{nm}$ (đỏ). (b) Hãy dùng @eq:rfr-min-deviation, giải theo $\delta_\mathrm{m}$, để tìm góc lệch nhỏ nhất của mỗi vạch qua một lăng kính có góc ở đỉnh $60^\circ$. (c) Hai vạch rời lăng kính cách nhau bao xa?
:::

::: exercise exr:col-fibre (Ánh sáng trong sợi quang) {level=2 kind=computation}
Một sợi thủy tinh dùng cho Internet có lõi chiết suất 1,48 bên trong một lớp vỏ mỏng chiết suất 1,46, như trên @fig:col-exr-fibre. (a) Hãy tìm góc giới hạn ở thành phân cách giữa lõi và lớp vỏ. (b) Một tia trong lõi gặp thành ở góc $\qty{85}{°}$ so với pháp tuyến. Nó có ở lại trong lõi không? (c) Vì sao lớp vỏ được làm bằng thủy tinh có chiết suất chỉ thấp hơn một chút, mà không để là không khí?
:::

::: figure fig:col-exr-fibre {fig=b1-10-exr-fibre width=0.8}
Mặt cắt dọc của một sợi thủy tinh: lõi chiết suất 1,48 nằm giữa hai lớp của lớp vỏ chiết suất 1,46. Một tia chạy dọc lõi theo đường gấp khúc, mỗi lần gặp thành ở góc lớn so với pháp tuyến và bị phản xạ. Đường gấp khúc được vẽ dốc hơn nhiều so với trong bài tập.
:::

::: exercise exr:col-diamond (Vì sao kim cương lấp lánh) {level=1 kind=computation}
Kim cương có $n = 2{,}42$. (a) Hãy tìm góc giới hạn của nó. (b) Hãy so sánh với nước. (c) Hãy dùng kết quả để giải thích vì sao ánh sáng đi vào một viên kim cương đã mài thường đi ra qua mặt trên, sau vài lần phản xạ bên trong.
:::
