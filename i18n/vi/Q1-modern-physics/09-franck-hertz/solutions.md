---
title: Lời giải
source: content/Q1-modern-physics/09-franck-hertz/solutions.md
source_hash: "308970c9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frh-collisions
1. Theo @eq:frh-elastic-fraction với $M = \qty{4.0026}{u}$ và $m_\mathrm{e} = \qty{5.48579909065e-4}{u}$, phần ấy bằng $5{,}48 \times 10^{-4}$. Con số này gấp 50 lần phần của thuỷ ngân, nhưng vẫn nhỏ.
2. Thuỷ ngân không có mức nào dưới khoảng $\qty{4.7}{eV}$. Electron có $\qty{4.5}{eV}$ chỉ có thể nảy ra, và mỗi lần nảy nó mất cỡ $1{,}1 \times 10^{-5}$ năng lượng. Electron có $\qty{5}{eV}$ thì đã vượt ngưỡng. Trong một va chạm không đàn hồi, nó có thể trao cho nguyên tử gần hết năng lượng và chỉ giữ lại vài phần mười electronvôn.
3. Ở nhiệt độ không đổi, mật độ $n$ tăng gấp đôi, nên theo @eq:frh-free-path quãng đường tự do trung bình giảm một nửa. Theo @eq:frh-survival, phần electron đi qua $\qty{1}{mm}$ khi đó là $e^{-2x/\ell}$, bằng bình phương phần cũ. Phần 0,1 trở thành 0,01.
:::

::: answer chk:frh-experiment
1. Electron kích thích nguyên tử ngay trước lưới chỉ còn rất ít năng lượng. Điện áp hãm đẩy nó quay lại, nên nó không tới được đồng hồ, và dòng điện giảm mạnh. Với $V_\mathrm{r} = 0$, những electron chậm ấy vẫn trôi tới cực góp, và các chỗ giảm trở nên nông.
2. Khoảng cách là $\qty{9.96}{V} - \qty{4.99}{V} = \qty{4.97}{V}$. Đỉnh đầu tiên nằm ở $E_\mathrm{x}/e + V_\mathrm{c}$, nên $V_\mathrm{c} = \qty{4.99}{V} - \qty{4.97}{V} = \qty{0.02}{V}$.
3. Electron rời catôt với năng lượng trải rộng, và quãng đường tự do sau ngưỡng của chúng khác nhau một cách ngẫu nhiên. Vì vậy ở điện áp nào cũng có những electron kích thích nguyên tử đủ sớm để thu được hơn $eV_\mathrm{r}$ trước khi tới lưới. Những electron khác đi qua lưới mà không va chạm.
:::

::: answer chk:frh-meaning
1. Năng lượng là $\qty{1239.842}{eV.nm}/\qty{184.9}{nm} = \qty{6.705}{eV}$. Electron đã rơi qua $\qty{5.5}{V}$ chỉ có $\qty{5.5}{eV}$, nên không thể nâng nguyên tử lên mức $6^1P_1$.
2. Khoảng cách giữa đáy 9 và đáy 10 là $\Delta V_{10}$, còn khoảng cách giữa đáy 1 và đáy 2 là $\Delta V_2$. Tỉ số của chúng là $(1 + 19 \times 0{,}005)/(1 + 3 \times 0{,}005) = 1{,}079$, nên khoảng cách thứ nhất lớn hơn 7,9 phần trăm.
3. Hệ số góc giảm. Lò nóng hơn cho hơi đặc hơn, do đó $\ell$ ngắn hơn, mà $S = 2(E_\mathrm{x}/e)\,\ell/L$. Trong bài thí nghiệm, nó giảm từ $\qty{0.0479}{V}$ xuống $\qty{0.0200}{V}$.
:::

::: answer chk:frh-neon
1. Nó chỉ kích thích được nhóm 3s, từ 16,619 đến $\qty{16.848}{eV}$, vì nhóm 3p bắt đầu từ $\qty{18.382}{eV}$. Nó giữ lại ít nhất $\qty{17.5}{eV} - \qty{16.848}{eV} = \qty{0.65}{eV}$. Ngưỡng ở @eq:frh-threshold chỉ thêm chưa tới $\qty{0.001}{eV}$.
2. Trong chân không, bước sóng là $\qty{640.22}{nm} \times 1{,}00028 = \qty{640.399}{nm}$, nên photon mang $\qty{1239.842}{eV.nm}/\qty{640.399}{nm} = \qty{1.9360}{eV}$. Vạch xuất phát từ $\qty{16.6191}{eV} + \qty{1.9360}{eV} = \qty{18.5551}{eV}$, tức mức 3p ở $\qty{149657.0392}{cm^{-1}}$.
3. Nguyên tử neon ở một mức 3p rơi xuống 3s và phát ánh sáng đỏ, cam hay vàng, thứ ánh sáng đi qua được thuỷ tinh. Mức thuỷ ngân mà va chạm đạt tới phát ánh sáng tử ngoại $\qty{253.7}{nm}$, mắt không thấy được. Thuỷ ngân cũng có vạch nhìn thấy, nhưng chúng xuất phát từ các mức gần $\qty{7.7}{eV}$. Electron đã mất năng lượng ở 4,7 đến $\qty{4.9}{eV}$ từ lâu trước khi đạt tới những năng lượng ấy.
:::

::: answer chk:frh-ionization
1. Ion hoá natri cần $\qty{5.139}{eV}$, còn kích thích neon lên mức 3p cao nhất cần $\qty{18.966}{eV}$. Bậc của neon lớn hơn 3,69 lần.
2. $Z_\mathrm{eff} = 2\sqrt{5{,}392/13{,}606} = 1{,}259$.
3. Photon thì không. Không có mức nào ở $\qty{4.80}{eV}$: mức $6^3P_1$ nằm ở $\qty{4.886}{eV}$, còn mức $6^3P_0$ ở $\qty{4.667}{eV}$ thì một photon không thể đưa nguyên tử từ trạng thái cơ bản lên được. Electron thì được. Nó kích thích mức $6^3P_0$ và giữ lại khoảng $\qty{0.13}{eV}$.
:::

::: answer chk:frh-sticker
1. Xét riêng về năng lượng thì được. Photon xanh lục $\qty{525}{nm}$ mang $\qty{2.36}{eV}$, nhiều hơn $\qty{2.07}{eV}$ của photon cam $\qty{600}{nm}$. Nó có nạp được thật hay không còn tuỳ phổ kích thích của vật liệu ấy.
2. Phần các lần thử nâng được electron ra khỏi bẫy tỉ lệ với $e^{-E_\mathrm{t}/(k_\mathrm{B}T)}$. Với $\qty{0.65}{eV}$, phần ấy là $e^{-26} \approx 5 \times 10^{-12}$, còn với $\qty{0.2}{eV}$ là $e^{-8} \approx 3 \times 10^{-4}$. Bẫy nông cạn nhanh hơn khoảng $7 \times 10^{7}$ lần, nên ánh sáng của nó tắt trong chưa tới một giây.
3. LED lam cho $58{,}7/119{,}7 = 0{,}49$ ánh sáng của LED tím. Tỉ số này đến từ phổ kích thích, có giá trị 40,2 ở $\qty{450}{nm}$ và 80,2 ở $\qty{405}{nm}$, tức tỉ số 0,50.
:::

## Bài tập

::: answer exr:frh-neon-share
(a) Phần ấy bằng $1{,}087 \times 10^{-4}$, tức $\qty{4.35e-4}{eV}$. (b) Khoảng 2650 va chạm.
:::

::: solution exr:frh-neon-share
(a) Theo @eq:frh-elastic-fraction với $m_\mathrm{e} = \qty{5.48579909065e-4}{u}$ và $M = \qty{20.180}{u}$, phần ấy là $f = 4m_\mathrm{e}M/(m_\mathrm{e} + M)^2 = 1{,}087 \times 10^{-4}$. Electron mất $f \times \qty{4.0}{eV} = \qty{4.35e-4}{eV}$. (b) Mỗi va chạm nhân năng lượng với $1 - f$. Sau $N$ va chạm, năng lượng là $\qty{4.0}{eV} \times (1 - f)^N$, và nó đạt $\qty{3.0}{eV}$ khi $N = \ln(0{,}75)/\ln(1 - f) = 2646$. Va chạm thực không phải lúc nào cũng trực diện, và trung bình mất ít hơn, nên cần còn nhiều va chạm hơn nữa.
:::

::: answer exr:frh-proton-threshold
(a) Nhiều hơn $\qty{0.0056}{eV}$. (b) $\qty{20.39}{eV}$, cỡ gấp đôi mức năng lượng. (c) Trong hệ khối tâm, electron có gần như toàn bộ năng lượng để dùng, còn proton chỉ có khoảng một nửa.
:::

::: solution exr:frh-proton-threshold
(a) Theo @eq:frh-threshold, năng lượng thêm là $E_\mathrm{x}m_\mathrm{e}/M = \qty{10.199}{eV} \times 5{,}48579909065 \times 10^{-4}/1{,}00783 = \qty{0.0056}{eV}$. (b) Lập luận ấy đúng cho mọi hạt bắn khối lượng $m$: năng lượng trong hệ khối tâm là $KM/(m + M)$, và nó phải đạt tới $E_\mathrm{x}$. Vậy $K_\mathrm{th} = E_\mathrm{x}(1 + m/M) = \qty{10.199}{eV} \times (1 + 1{,}00728/1{,}00783) = \qty{20.39}{eV}$. (c) Động lượng phải được bảo toàn. Sau va chạm, khối tâm vẫn chuyển động, và động năng của nó không vào được nguyên tử. Với electron nhẹ, phần này bằng $m_\mathrm{e}/(m_\mathrm{e} + M)$ của $K$, rất nhỏ. Với proton va vào nguyên tử hiđrô, nó bằng khoảng một nửa.
:::

::: answer exr:frh-free-path-1914
(a) $\ell = \qty{0.302}{mm}$. (b) Khoảng 130. (c) 0,036, tức 3,6 phần trăm.
:::

::: solution exr:frh-free-path-1914
(a) Ở $T = \qty{388.15}{K}$, công thức cho $p = \qty{84.56}{Pa}$, nên $n = p/(k_\mathrm{B}T) = \qty{1.578e22}{m^{-3}}$. Theo @eq:frh-free-path, $\ell = 1/(n\sigma) = \qty{3.018e-4}{m} = \qty{0.302}{mm}$. (b) Khoảng cách giữa các điện cực chứa $\qty{40}{mm}/\qty{0.302}{mm} = 132$ quãng đường tự do trung bình, nên electron kích thích nguyên tử nhiều lần trước khi tới lưới. (c) Theo @eq:frh-survival, phần ấy là $e^{-1/0{,}302} = 0{,}036$.
:::

::: answer exr:frh-two-hits
Ở $\qty{10.5}{V}$, các cú va chạm xảy ra tại $0{,}467L$ và $0{,}933L$, và electron quay lại. Ở $\qty{12.0}{V}$, chúng xảy ra tại $0{,}408L$ và $0{,}817L$, và electron tới cực góp với $\qty{0.7}{eV}$.
:::

::: solution exr:frh-two-hits
Electron thu $eV_\mathrm{a}$ đều trên độ dài $L$, nên nó đạt $\qty{4.9}{eV}$ sau quãng $(4{,}9/V_\mathrm{a})L$ tính từ chỗ dừng cuối. Ở $\qty{10.5}{V}$, nó kích thích nguyên tử tại $(4{,}9/10{,}5)L = 0{,}467L$ và tại $0{,}933L$. Trên đoạn cuối $0{,}067L$, nó chỉ thu được $\qty{0.7}{eV}$, ít hơn $eV_\mathrm{r} = \qty{1.5}{eV}$, nên quay lại trước khi tới cực góp. Điện áp này nằm ngay trên chỗ giảm thứ hai. Ở $\qty{12.0}{V}$, các cú va chạm xảy ra tại $0{,}408L$ và $0{,}817L$. Khi đó electron thu thêm $12{,}0 \times (1 - 0{,}817)\ \mathrm{eV} = \qty{2.2}{eV}$ trước khi tới lưới và tới cực góp với $\qty{0.7}{eV}$.
:::

::: answer exr:frh-kurve3-fit
(a) $S = \qty{4.915}{V}$ và $A = \qty{-0.197}{V}$. (b) Các phần dư là $+0{,}042$; $-0{,}083$ và $\qty{+0.042}{V}$, độ lệch chuẩn của chúng là $\qty{0.102}{V}$, và sai số chuẩn của $S$ là $\qty{0.072}{V}$. (c) Riêng sai số đọc cho $\qty{0.021}{V}$.
:::

::: solution exr:frh-kurve3-fit
(a) Với $k = 1, 2, 3$, bậc trung bình là 2 và điện áp trung bình là $\qty{9.633}{V}$. Hệ số góc là $S = \sum(k - 2)(V_k - 9{,}633)/\sum(k - 2)^2 = (14{,}59 - 4{,}76)/2\ \mathrm{V} = \qty{4.915}{V}$, và $A = 9{,}633 - 2 \times 4{,}915 = \qty{-0.197}{V}$. (b) Đường thẳng cho 4,718; 9,633 và $\qty{14.548}{V}$, nên các phần dư là $+0{,}042$; $-0{,}083$ và $\qty{+0.042}{V}$. Đường thẳng qua ba điểm để lại một bậc tự do, nên $s = \sqrt{0{,}0104/1}\ \mathrm{V} = \qty{0.102}{V}$. Sai số chuẩn của hệ số góc là $s/\sqrt{\sum(k - 2)^2} = 0{,}102/\sqrt{2}\ \mathrm{V} = \qty{0.072}{V}$. (c) Riêng sai số đọc $\qty{0.03}{V}$ sẽ cho $0{,}03/\sqrt{2}\ \mathrm{V} = \qty{0.021}{V}$. Độ tản mạn lớn hơn cỡ ba lần. Tuy vậy, với một bậc tự do, chính $s$ cũng được biết rất kém.
:::

::: answer exr:frh-which-levels
(a) $\qty{184.95}{nm}$. (b) Ở $\qty{5.0}{eV}$: $6^3P_0$ và $6^3P_1$. Ở $\qty{6.0}{eV}$: thêm cả $6^3P_2$, nhưng không tới $6^1P_1$.
:::

::: solution exr:frh-which-levels
(a) Theo @eq:pho-photon-energy, $\lambda = \qty{1239.842}{eV.nm}/\qty{6.7037}{eV} = \qty{184.95}{nm}$. (b) Electron có thể nâng nguyên tử lên bất kì mức nào không cao hơn động năng của chính nó. Ngưỡng ở @eq:frh-threshold chỉ cao hơn vài phần triệu. Ở $\qty{5.0}{eV}$, nó đạt tới $6^3P_0$ ở $\qty{4.667}{eV}$ và $6^3P_1$ ở $\qty{4.886}{eV}$. Ở $\qty{6.0}{eV}$, nó đạt thêm $6^3P_2$ ở $\qty{5.461}{eV}$. Mức $6^1P_1$ ở $\qty{6.704}{eV}$ vẫn nằm ngoài tầm với.
:::

::: answer exr:frh-spacing-growth
(a) $\Delta V_2 = \qty{4.720}{V}$ và $\Delta V_{12} = \qty{5.054}{V}$. (b) $\qty{4.775}{V}$ và $\qty{4.845}{V}$, với trung bình $\qty{4.810}{V}$. (c) Chỉ một cách đại khái: giá trị này thấp hơn giá trị năm 1914 cỡ 1,8 sai số chuẩn, và mô hình không hợp lắm với ống ấy.
:::

::: solution exr:frh-spacing-growth
(a) Ở đây $\ell/L = 0{,}025/7 = 0{,}003571$. Theo @eq:frh-spacing, $\Delta V_2 = 4{,}67 \times (1 + 3 \times 0{,}003571)\ \mathrm{V} = \qty{4.720}{V}$ và $\Delta V_{12} = 4{,}67 \times (1 + 23 \times 0{,}003571)\ \mathrm{V} = \qty{5.054}{V}$. (b) Bây giờ $\ell/L = 0{,}30/40 = 0{,}0075$, nên $\Delta V_2 = 4{,}67 \times 1{,}0225\ \mathrm{V} = \qty{4.775}{V}$ và $\Delta V_3 = 4{,}67 \times 1{,}0375\ \mathrm{V} = \qty{4.845}{V}$. Trung bình của chúng là $\qty{4.810}{V}$. (c) Độ chênh so với $\qty{4.90}{V}$ là $\qty{0.09}{V}$, tức $0{,}09/0{,}05 = 1{,}8$ sai số chuẩn. Riêng điều này chưa loại được mức ở $\qty{4.67}{eV}$. Nhưng ống năm 1914 có một sợi dây đặt trong lưới hình trụ, nên điện trường mạnh nhất ở gần dây và còn xa mới đều. Mô hình giả thiết điện trường đều, nên với ống ấy nó chỉ là một chỉ dẫn đại khái.
:::

::: answer exr:frh-sigma-175
(a) $\ell = \qty{0.0285}{mm}$. (b) $p = \qty{999.7}{Pa}$, $n = \qty{1.616e23}{m^{-3}}$ và $\sigma = \qty{2.17e-19}{m^2}$. (c) $\ell = \qty{0.0407}{mm}$ và $\sigma = \qty{1.52e-19}{m^2}$.
:::

::: solution exr:frh-sigma-175
(a) Theo bước 2 của bài thí nghiệm, $\ell = LS/(2E_\mathrm{x}/e) = \qty{7}{mm} \times 0{,}0380/(2 \times 4{,}67) = \qty{0.0285}{mm}$. (b) Ở $T = \qty{448.15}{K}$, công thức ở @ex:frh-free-path cho $p = \qty{999.7}{Pa}$. Khi đó $n = p/(k_\mathrm{B}T) = \qty{1.616e23}{m^{-3}}$ và $\sigma = 1/(n\ell) = \qty{2.17e-19}{m^2}$. (c) Với $L = \qty{10}{mm}$, $\ell$ tăng theo cùng tỉ lệ lên $\qty{0.0407}{mm}$, giá trị mà Bảng I của bài báo in là $\qty{0.041}{mm}$. Khi đó $\sigma = 1/(n\ell) = \qty{1.52e-19}{m^2}$. Tiết diện phụ thuộc vào $L$, và bài báo cho hai giá trị của $L$.
:::

::: answer exr:frh-neon-uv
(a) $\qty{16.6708}{eV}$ và $\qty{16.8481}{eV}$. (b) $\qty{74.372}{nm}$ và $\qty{73.590}{nm}$. (c) Chính khí neon và mọi vật liệu làm cửa sổ đều hấp thụ ánh sáng ấy.
:::

::: solution exr:frh-neon-uv
(a) Năng lượng của một mức bằng $hc$ nhân số sóng của nó, với $hc = \qty{1.239842e-4}{eV.cm}$. Điều này cho $\qty{134459.2871}{cm^{-1}} \times hc = \qty{16.6708}{eV}$ và $\qty{135888.7173}{cm^{-1}} \times hc = \qty{16.8481}{eV}$. (b) Bước sóng trong chân không là nghịch đảo của số sóng: $1/\qty{134459.2871}{cm^{-1}} = \qty{74.372}{nm}$ và $1/\qty{135888.7173}{cm^{-1}} = \qty{73.590}{nm}$. (c) Các nguyên tử neon ở trạng thái cơ bản hấp thụ những photon này rồi phát lại, nên ánh sáng chỉ rời chất khí một cách chậm chạp (@sec:frh-neon). Phần tới được thành ống thì bị thuỷ tinh hấp thụ. Không cửa sổ nào cho ánh sáng ngắn như vậy đi qua: ngay cả liti florua, vật liệu trong suốt nhất, cũng chặn ánh sáng dưới khoảng $\qty{105}{nm}$.
:::

::: answer exr:frh-layer-places
(b) Ở $\qty{40}{V}$: 0,648. Ở $\qty{60}{V}$: 0,385 và 0,770. Ở $\qty{80}{V}$: 0,274; 0,548 và 0,822. (c) $\qty{48.67}{V}$ và $\qty{67.67}{V}$.
:::

::: solution exr:frh-layer-places
(a) Trong điện trường đều, năng lượng electron nhận được tăng tỉ lệ với quãng đường nó đi. Trên cả khoảng giữa hai lưới nó sẽ nhận $e(V_\mathrm{a} - V_0)$, nên nó đạt $e\,\Delta V$ sau phần $\Delta V/(V_\mathrm{a} - V_0)$ của khoảng cách. Ở đó nó kích thích một nguyên tử, lớp sáng thứ nhất hiện ra, và electron bắt đầu lại từ trạng thái nghỉ. Mỗi lớp sau nằm xa thêm đúng một quãng như thế, nên lớp thứ $k$ nằm ở $k\,\Delta V/(V_\mathrm{a} - V_0)$, chừng nào giá trị này còn không quá 1. (b) Ở $\qty{40}{V}$, $V_\mathrm{a} - V_0 = \qty{29.33}{V}$, và có một lớp ở $19{,}00/29{,}33 = 0{,}648$. Ở $\qty{60}{V}$, khoảng giữa hai lưới chứa $\qty{49.33}{V}$, và các lớp nằm ở 0,385 và 0,770. Ở $\qty{80}{V}$, nó chứa $\qty{69.33}{V}$, và các lớp nằm ở 0,274; 0,548 và 0,822. (c) Lớp thứ nhất nằm ở giữa khi $V_\mathrm{a} - V_0 = 2\,\Delta V$, tức ở $\qty{48.67}{V}$. Hai lớp nằm ở một phần ba và hai phần ba khi $V_\mathrm{a} - V_0 = 3\,\Delta V$, tức ở $\qty{67.67}{V}$. Ở những điện áp này, một lớp mới vừa hình thành tại lưới. Vậy đó là các điểm của đường thẳng, gần các số đọc 48 và $\qty{68}{V}$.
:::

::: answer exr:frh-neon-mix
(a) Khoảng 8 phần trăm với $\qty{18.5}{V}$ và 23 phần trăm với $\qty{18.2}{V}$. (b) Năng lượng nhận thêm sau khi vượt ngưỡng làm khoảng cách lớn quá, nên phần thật lớn hơn. (c) Giả thiết rằng mọi va chạm có năng lượng trung bình của nhóm mình.
:::

::: hint exr:frh-neon-mix
Viết năng lượng mất trung bình bằng $f$ nhân năng lượng 3s cộng $1 - f$ nhân năng lượng 3p, rồi giải ra $f$. Với câu (b), hãy nhớ lại vì sao các khoảng cách của thuỷ ngân tăng theo bậc (@eq:frh-spacing).
:::

::: solution exr:frh-neon-mix
(a) Gọi $f$ là phần va chạm kết thúc ở 3s. Năng lượng mất trung bình khi đó là $f \times \qty{16.713}{eV} + (1 - f) \times \qty{18.656}{eV}$. Cho nó bằng $e$ nhân khoảng cách, ta được $f = (18{,}656 - 18{,}5)/(18{,}656 - 16{,}713) = 0{,}080$ với $\qty{18.5}{V}$ và $f = (18{,}656 - 18{,}2)/1{,}943 = 0{,}235$ với $\qty{18.2}{V}$. (b) Trong thuỷ ngân, electron còn đi thêm chừng một quãng đường tự do trung bình sau khi vượt ngưỡng, và nhận thêm năng lượng trên quãng ấy (@eq:frh-spacing). Vì thế khoảng cách lớn hơn năng lượng mất trung bình. Năng lượng mất trung bình thật thấp hơn khoảng cách, nên phần 3s thật lớn hơn các ước lượng trên. Các ước lượng ấy là cận dưới. (c) Giả thiết yếu nhất là các mức trong mỗi nhóm được đạt tới thường xuyên như nhau. Các mức 3p trải trên $\qty{0.58}{eV}$, nên một cách gán trọng số khác dời năng lượng mất trung bình tới khoảng $\qty{0.3}{eV}$. Điều đó làm $f$ thay đổi tới khoảng 0,15. Hai lần đo cũng khác nhau ở điện áp điều khiển và điện áp hãm, nên hai phần ấy không nhất thiết phải bằng nhau.
:::

::: answer exr:frh-photo-ionize
(a) $\qty{241.26}{nm}$. (b) $\qty{1.060}{eV}$. (c) Không. Photon của nó chỉ mang $\qty{2.10}{eV}$, nhưng chúng bị hấp thụ và nâng nguyên tử từ 3s lên 3p.
:::

::: solution exr:frh-photo-ionize
(a) Photon phải mang ít nhất $E_\mathrm{i}$, nên $\lambda \le hc/E_\mathrm{i} = \qty{1239.842}{eV.nm}/\qty{5.13908}{eV} = \qty{241.26}{nm}$. (b) Photon mang $\qty{1239.842}{eV.nm}/\qty{200}{nm} = \qty{6.1992}{eV}$, và electron giữ $\qty{6.1992}{eV} - \qty{5.1391}{eV} = \qty{1.060}{eV}$. (c) Photon $\qty{589}{nm}$ mang $\qty{1239.842}{eV.nm}/\qty{589}{nm} = \qty{2.10}{eV}$, thấp hơn nhiều so với $E_\mathrm{i}$. Nó khớp với bậc từ mức cơ bản 3s lên mức 3p, nên hơi natri lạnh hấp thụ nó. Đó là vạch vàng tối của natri trong phổ Mặt Trời (@sec:bhr-sun-and-flames).
:::

::: answer exr:frh-zeff-alkali
(a) 1,259; 1,844; 2,259; 2,770 và 3,210. (b) $n^*$ lần lượt bằng 1,589; 1,627; 1,770; 1,805 và 1,869, với độ hụt 0,411; 1,373; 2,230; 3,195 và 4,131. (c) $Z_\mathrm{eff}$ và độ hụt tăng dần xuống cột, còn $n^*$ luôn dưới 2.
:::

::: solution exr:frh-zeff-alkali
(a) Từ $E_\mathrm{i} = \qty{13.6057}{eV} \times Z_\mathrm{eff}^2/n^2$, ta có $Z_\mathrm{eff} = n\sqrt{E_\mathrm{i}/\qty{13.6057}{eV}}$. Với liti, giá trị này là $2\sqrt{5{,}39172/13{,}6057} = 1{,}259$. Natri, kali, rubiđi và xesi cho 1,844; 2,259; 2,770 và 3,210. (b) Với $Z_\mathrm{eff} = 1$, $n^* = \sqrt{\qty{13.6057}{eV}/E_\mathrm{i}}$. Điều này cho 1,589; 1,627; 1,770; 1,805 và 1,869. Các độ hụt lượng tử $n - n^*$ là 0,411; 1,373; 2,230; 3,195 và 4,131. Khối lượng rút gọn làm các giá trị này thay đổi chưa tới một đơn vị ở chữ số cuối. (c) Dọc xuống cột, năng lượng ion hoá chỉ giảm từ 5,4 xuống $\qty{3.9}{eV}$, dù $n$ tăng từ 2 lên 6. Một điện tích trần $e$ sẽ cho mức giảm từ 3,4 xuống $\qty{0.38}{eV}$. Mỗi nguyên tử nặng hơn có phần lõi lớn hơn, chứa nhiều điện tích hơn. Electron s ngoài cùng dành một phần thời gian ở bên trong lõi ấy và cảm nhận nhiều điện tích hạt nhân hơn, nên $Z_\mathrm{eff}$ tăng. Độ hụt tăng gần một đơn vị với mỗi lớp mới, nên $n^*$ vẫn dưới 2.
:::

::: answer exr:frh-sticker-leds
(a) $\qty{2.049}{eV}$ và $\qty{2.101}{eV}$. (b) Không. (c) $\qty{2.638}{eV}$. Giá trị này nằm trong khoảng từ 2,36 đến $\qty{2.76}{eV}$ mà bản ghi đặt ngưỡng vào, và nằm ngoài đường cong đã đo.
:::

::: solution exr:frh-sticker-leds
(a) $E_\mathrm{ph} = \qty{1239.842}{eV.nm}/\qty{605}{nm} = \qty{2.049}{eV}$ với LED cam và $\qty{1239.842}{eV.nm}/\qty{590}{nm} = \qty{2.101}{eV}$ với LED vàng. (b) Cả hai đều thấp hơn $\qty{2.36}{eV}$ của LED xanh lục, vốn đã không cho ánh sáng nào. Chúng cũng thấp hơn $\qty{2.38}{eV}$ của photon xanh lục sẽ thoát ra. Vậy không LED nào trong hai LED này nạp được miếng dán, dù sáng đến đâu. (c) LED lam cho $\qty{1239.842}{eV.nm}/\qty{470}{nm} = \qty{2.638}{eV}$. Bản ghi chỉ đặt ngưỡng trong khoảng từ 2,36 đến $\qty{2.76}{eV}$, còn $\qty{470}{nm}$ nằm ngoài $\qty{450}{nm}$, nơi đường cong kích thích ở @fig:frh-sticker-spectra kết thúc. Chỉ một phép đo với chính LED ấy mới trả lời được.
:::

::: answer exr:frh-sticker-freezer
(a) Khoảng 46 lần. (b) Khoảng 92 giờ, gần bốn ngày. (c) Khoảng 84 phần trăm. Khi ấm lên, nó sáng gần bằng lúc nửa giờ sau một lần nạp mới. (d) Các bẫy có nhiều độ sâu khác nhau.
:::

::: hint exr:frh-sticker-freezer
Tỉ số của hai tốc độ là $\exp[(E_\mathrm{t}/k_\mathrm{B})(1/T_1 - 1/T_2)]$, với nhiệt độ tính bằng kelvin. Thời gian giảm một nửa tăng theo đúng tỉ số mà tốc độ giảm.
:::

::: solution exr:frh-sticker-freezer
(a) Tỉ số của hai tốc độ là $\exp[(E_\mathrm{t}/k_\mathrm{B})(1/T_1 - 1/T_2)]$ với $T_1 = \qty{255.15}{K}$ và $T_2 = \qty{293.15}{K}$. Ở đây $E_\mathrm{t}/k_\mathrm{B} = \qty{0.65}{eV}/k_\mathrm{B} = \qty{7543}{K}$ và $1/T_1 - 1/T_2 = \qty{5.081e-4}{K^{-1}}$, nên tỉ số là $e^{3{,}832} = 46{,}2$. (b) Thời gian giảm một nửa tăng theo cùng tỉ số, thành $\qty{2}{h} \times 46{,}2 = \qty{92}{h}$. (c) Sau 24 giờ với thời gian giảm một nửa $\qty{92.3}{h}$, phần còn lại là $2^{-24/92{,}3} = 0{,}835$. Trong ngăn đá, độ sáng mờ hơn 46 lần so với ở nhiệt độ phòng và khó thấy. Khi miếng dán ấm trở lại, độ sáng quay về bằng 0,835 độ sáng lúc mới nạp. Ở $\qty{20}{°C}$, nó đạt phần ấy sau $\qty{2}{h} \times 24/92{,}3 = \qty{0.52}{h}$, khoảng nửa giờ. (d) Một độ sâu cho một hàm mũ. Các bẫy nông cạn trước và cho đoạn giảm nhanh lúc đầu, còn các bẫy sâu cho phần đuôi chậm. Vì thế miếng dán thật có bẫy với nhiều độ sâu, và $\qty{0.65}{eV}$ là một độ sâu điển hình.
:::
