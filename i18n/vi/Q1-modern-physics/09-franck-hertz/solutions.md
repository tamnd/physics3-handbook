---
title: Lời giải
source: content/Q1-modern-physics/09-franck-hertz/solutions.md
source_hash: "38484c75"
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
(a) Với $k = 1, 2, 3$, bậc trung bình là 2 và điện áp trung bình là $\qty{9.633}{V}$. Hệ số góc là $S = \sum(k - 2)(V_k - 9{,}633)/\sum(k - 2)^2 = (14{,}59 - 4{,}76)/2\ \mathrm{V} = \qty{4.915}{V}$, và $A = 9{,}633 - 2 \times 4{,}915 = \qty{-0.197}{V}$. (b) Đường thẳng cho 4,718; 9,633 và $\qty{14.548}{V}$, nên các phần dư là $+0{,}042$; $-0{,}083$ và $\qty{+0.042}{V}$. Đường thẳng qua ba điểm để lại một bậc tự do, nên $s = \sqrt{0{,}0104/1}\ \mathrm{V} = \qty{0.102}{V}$. Sai số chuẩn của hệ số góc là $s/\sqrt{\sum(k - 2)^2} = 0{,}102/\sqrt{2}\ \mathrm{V} = \qty{0.072}{V}$. (c) Riêng sai số đọc $\qty{0.03}{V}$ sẽ cho $0{,}03/\sqrt{2}\ \mathrm{V} = \qty{0.021}{V}$. Độ tản mát lớn hơn cỡ ba lần. Tuy vậy, với một bậc tự do, chính $s$ cũng được biết rất kém.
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
