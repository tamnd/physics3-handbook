---
title: Bài tập
source: content/Q1-modern-physics/09-franck-hertz/exercises.md
source_hash: "6c9f3ffd"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Va chạm đàn hồi và không đàn hồi của electron

::: exercise exr:frh-neon-share (Electron trong neon) {level=1 kind=computation}
Một electron có $\qty{4.0}{eV}$ va trực diện vào một nguyên tử neon khối lượng $\qty{20.180}{u}$, và va chạm là đàn hồi. (a) Electron trao cho nguyên tử bao nhiêu phần động năng của nó, và đó là bao nhiêu năng lượng? (b) Cần bao nhiêu va chạm như thế để đưa electron từ $\qty{4.0}{eV}$ xuống $\qty{3.0}{eV}$? Coi mọi va chạm đều trực diện.
:::

::: exercise exr:frh-proton-threshold (Một hạt bắn nặng) {level=2 kind=derivation}
Mức kích thích đầu tiên của nguyên tử hiđrô nằm trên trạng thái cơ bản $\qty{10.199}{eV}$. (a) Theo @eq:frh-threshold, electron phải có nhiều hơn $\qty{10.199}{eV}$ bao nhiêu để kích thích một nguyên tử hiđrô đứng yên? (b) Lặp lại lập luận cho một proton khối lượng $\qty{1.00728}{u}$ va vào một nguyên tử hiđrô khối lượng $\qty{1.00783}{u}$. (c) Vì sao ngưỡng quan trọng với proton mà không quan trọng với electron?
:::

::: exercise exr:frh-free-path-1914 (Hơi thuỷ ngân năm 1914) {level=2 kind=computation}
Franck và Hertz giữ ống của họ ở khoảng $\qty{115}{°C}$. Dùng áp suất hơi ở @ex:frh-free-path và $\sigma = \qty{2.1e-19}{m^2}$. (a) Tìm quãng đường tự do trung bình của các va chạm kích thích. (b) Khoảng cách $\qty{4}{cm}$ giữa các điện cực của họ chứa bao nhiêu quãng đường tự do trung bình? (c) Trong số các electron vượt ngưỡng, bao nhiêu phần đi được $\qty{1}{mm}$ mà không kích thích nguyên tử nào?
:::

## Thí nghiệm Franck-Hertz

::: exercise exr:frh-two-hits (Hai cú va chạm trong ống) {level=1 kind=computation}
Dùng mô hình đơn giản nhất ở @fig:frh-potential, với $E_\mathrm{x} = \qty{4.9}{eV}$ và $V_\mathrm{r} = \qty{1.5}{V}$. Với $V_\mathrm{a} = \qty{10.5}{V}$ và với $V_\mathrm{a} = \qty{12.0}{V}$, hãy tìm những chỗ electron kích thích nguyên tử, và cho biết nó có tới được cực góp không.
:::

::: exercise exr:frh-kurve3-fit (Ba đỉnh xác định hệ số góc tốt đến đâu) {level=2 kind=data}
Kurve 3 năm 1914 có các đỉnh tại 4,76; 9,55 và $\qty{14.59}{V}$ (@xp:frh-1914). (a) Khớp đường thẳng $V_k = A + Sk$ với ba đỉnh bằng phương pháp bình phương tối thiểu. (b) Tìm các phần dư, độ lệch chuẩn của chúng và sai số chuẩn của $S$. (c) So sai số này với sai số mà riêng một sai số đọc $\qty{0.03}{V}$ trên mỗi đỉnh gây ra.
:::

## Ý nghĩa của các đỉnh

::: exercise exr:frh-which-levels (Electron đạt tới được những mức nào?) {level=1 kind=computation}
Dùng các mức ở @fig:frh-hg-levels. (a) Tìm bước sóng trong chân không của vạch đi từ mức $6^1P_1$, ở $\qty{6.7037}{eV}$, về trạng thái cơ bản. (b) Trong bốn mức kích thích thấp nhất, electron có $\qty{5.0}{eV}$ kích thích được những mức nào, và electron có $\qty{6.0}{eV}$ kích thích được những mức nào?
:::

::: exercise exr:frh-spacing-growth (Khoảng cách tăng nhanh đến đâu) {level=2 kind=computation}
Lấy $E_\mathrm{x} = \qty{4.67}{eV}$ trong @eq:frh-spacing. (a) Một ống hiện đại có $L = \qty{7}{mm}$ và $\ell = \qty{0.025}{mm}$. Tìm các khoảng cách $\Delta V_2$ và $\Delta V_{12}$. (b) Ống năm 1914 có $L = \qty{40}{mm}$ và, theo @exr:frh-free-path-1914, $\ell = \qty{0.30}{mm}$. Tìm $\Delta V_2$, $\Delta V_3$ và trung bình của chúng. (c) Franck và Hertz tìm được $\qty{4.90(5)}{V}$. Theo mô hình, khoảng cách của họ có thể đến từ mức ở $\qty{4.67}{eV}$ không?
:::

::: exercise exr:frh-sigma-175 (Tiết diện ở 175 °C) {level=2 kind=data}
Ở $\qty{175}{°C}$, bài thí nghiệm cho hệ số góc $S = \qty{0.0380}{V}$ (@lab:frh-spacing). (a) Tìm $\ell$ với $L = \qty{7}{mm}$ và $E_\mathrm{x} = \qty{4.67}{eV}$. (b) Tìm áp suất hơi, mật độ nguyên tử và $\sigma$. (c) Làm lại câu (a) và câu (b) với $L = \qty{10}{mm}$.
:::
