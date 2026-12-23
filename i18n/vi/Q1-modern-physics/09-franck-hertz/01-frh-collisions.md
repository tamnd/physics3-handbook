---
title: Va chạm đàn hồi và không đàn hồi của electron
source: content/Q1-modern-physics/09-franck-hertz/01-frh-collisions.md
source_hash: "72222f9e"
translator: agent
reviewed_by: ""
---

Electron đi qua chất khí va vào hết nguyên tử này đến nguyên tử khác. Muốn đọc đường cong dòng điện ở @fig:frh-opening, ta cần biết một cú va chạm làm gì với electron. Khi nảy ra, electron mất bao nhiêu năng lượng, và khi nào nó có thể mất nhiều hơn? Hai định luật cơ học trả lời câu hỏi này, còn tiết diện ở Chương 6 cho biết các cú va chạm đến dày hay thưa.

## Electron nảy khỏi một nguyên tử nặng

Quả bóng nảy khỏi bức tường nặng giữ nguyên tốc độ, và electron nảy khỏi nguyên tử thuỷ ngân cũng gần như vậy. Cho electron khối lượng $m_\mathrm{e}$, động năng $K$ va trực diện vào nguyên tử khối lượng $M$ đang đứng yên. Nếu bên trong nguyên tử không có gì thay đổi, va chạm là đàn hồi: cả động lượng lẫn động năng đều được bảo toàn. M1 đã giải trường hợp này. Với tỉ số khối lượng $q = M/m_\mathrm{e}$, electron bật ra với vận tốc bằng $(1 - q)/(1 + q)$ lần vận tốc cũ (@eq:elastic-at-rest). Khi đó động năng của nó nhân với $(1 - q)^2/(1 + q)^2$, và nguyên tử nhận phần còn lại.

::: theorem thm:frh-elastic-fraction (Năng lượng trao đi trong va chạm đàn hồi trực diện) {lean="none: the share is a target of the Lean list of Q1 (algebra from the collision tie of M1) that is not written yet"}
Một electron khối lượng $m_\mathrm{e}$, động năng $K$ va trực diện vào một nguyên tử khối lượng $M$ đang đứng yên, và va chạm là đàn hồi. Khi đó electron trao cho nguyên tử phần
$$
\frac{\Delta K}{K} = \frac{4m_\mathrm{e}M}{(m_\mathrm{e} + M)^2}
$$ {#eq:frh-elastic-fraction}
động năng của nó.
:::

Chứng minh chỉ cần một dòng: $1 - (1 - q)^2/(1 + q)^2 = 4q/(1 + q)^2$, và thay $q = M/m_\mathrm{e}$ thì được @eq:frh-elastic-fraction. Với hai khối lượng bằng nhau, phần này bằng 1, như hai quả bóng giống nhau ở M1. Khi nguyên tử nặng hơn nhiều, phần ấy giảm theo $4m_\mathrm{e}/M$, @fig:frh-fraction. Nguyên tử thuỷ ngân có khối lượng $\qty{200.592}{u}$, electron có $\qty{5.48579909065e-4}{u}$, nên $q = 365657$ và $\Delta K/K = 1{,}0939 \times 10^{-5}$. Va chạm không trực diện làm electron lệch một góc nhỏ hơn và trao đi ít hơn. Nếu trong hệ khối tâm electron bật ra theo mọi hướng với cùng xác suất, thì trung bình nó trao đi một nửa phần của va chạm trực diện.

::: figure fig:frh-collision {fig=q1-09-collision width=1}
Hai va chạm trực diện của electron với một nguyên tử thuỷ ngân đứng yên. (a) Đàn hồi: electron quay lại với gần như nguyên tốc độ, còn nguyên tử chuyển động chậm hơn nhiều so với hình vẽ. (b) Không đàn hồi: nguyên tử nhận $\qty{4.89}{eV}$ vào bên trong, vẽ thành một vòng. Electron có $\qty{6}{eV}$ giữ lại $\qty{1.11}{eV}$, nên mũi tên của nó ngắn lại còn 0,43 lần mũi tên đầu. Kích thước không theo tỉ lệ.
:::

::: example ex:frh-four-ev (Electron 4 eV va vào nguyên tử thuỷ ngân)
Một electron có $\qty{4.0}{eV}$ va trực diện vào một nguyên tử thuỷ ngân đứng yên, và va chạm là đàn hồi. Electron mất bao nhiêu năng lượng, và sau đó nguyên tử chuyển động nhanh đến đâu?

Theo @eq:frh-elastic-fraction, electron mất $1{,}0939 \times 10^{-5} \times \qty{4.0}{eV} = \qty{4.38e-5}{eV}$. Tốc độ của nó là $v = \sqrt{2K/m_\mathrm{e}} = \qty{1.186e6}{m/s}$. Theo @eq:elastic-at-rest, nguyên tử bật đi với $2v/(1 + q) = \qty{6.49}{m/s}$, cỡ tốc độ đi bộ, còn electron quay lại với $0{,}9999945\,v$. Ngay cả một nghìn va chạm như thế cũng chỉ lấy của electron nhiều nhất $\qty{0.044}{eV}$.
:::

::: figure fig:frh-fraction {fig=q1-09-fraction width=1}
Phần động năng mà một hạt khối lượng $m$ trao cho một vật đứng yên khối lượng $M$ trong va chạm đàn hồi trực diện. Đường cong là @eq:frh-elastic-fraction, và các nguyên tử lấy nguyên tử khối chuẩn. Electron trao cho nguyên tử hiđrô $2{,}17 \times 10^{-3}$ năng lượng của nó, và cho nguyên tử thuỷ ngân $1{,}094 \times 10^{-5}$.
:::

Vậy trong hơi thuỷ ngân, electron giữ được năng lượng qua rất nhiều va chạm đàn hồi. Sau mỗi va chạm nó đổi hướng, nhưng điện trường trong ống vẫn tiếp tục tăng tốc cho nó. Đó là lí do đầu tiên khiến Franck và Hertz chọn thuỷ ngân: trên đường đi electron hầu như không mất gì, trừ khi có điều gì đó xảy ra bên trong một nguyên tử.

## Electron kích thích nguyên tử

Những lần nảy như thế không giải thích được các chỗ giảm của dòng điện, vì mỗi lần chỉ tốn rất ít năng lượng. Va chạm là không đàn hồi khi một phần động năng đi vào bên trong nguyên tử. Vật lí cổ điển hình dung nguyên tử như những điện tích gắn trên lò xo. Nguyên tử như vậy có thể nhận một ít năng lượng sau mỗi cú va chạm, và electron sẽ mất năng lượng một cách liên tục khi đi qua chất khí. Nguyên tử Bohr ở Chương 8 chỉ nhận năng lượng theo từng bậc: nó phải nhảy từ trạng thái cơ bản lên một trạng thái kích thích. Gọi $E_\mathrm{x}$ là năng lượng của trạng thái kích thích đầu tiên so với trạng thái cơ bản. Va chạm có thể trao cho nguyên tử $E_\mathrm{x}$ hoặc nhiều hơn, nhưng không bao giờ ít hơn.

Động lượng giới hạn phần năng lượng mà electron có thể trao. Trong hệ khối tâm, tổng động lượng bằng không, nên toàn bộ động năng trong hệ ấy có thể đi vào nguyên tử. Động năng đó bằng $KM/(m_\mathrm{e} + M)$ (@sec:centre-of-mass-frame), và nó phải đạt tới $E_\mathrm{x}$. Do đó electron chỉ kích thích được nguyên tử khi
$$
K \ge K_\mathrm{th} = E_\mathrm{x}\left(1 + \frac{m_\mathrm{e}}{M}\right),
$$ {#eq:frh-threshold}
gọi là ngưỡng của va chạm không đàn hồi. Với thuỷ ngân, biểu thức trong ngoặc bằng $1 + 2{,}73 \times 10^{-6}$. Khi đó một mức ở $\qty{4.8865}{eV}$ chỉ cần thêm $\qty{1.34e-5}{eV}$, nhỏ hơn rất nhiều so với bất kì điện áp nào thí nghiệm có thể cho thấy. Ở độ chính xác này, electron kích thích nguyên tử ngay khi động năng của nó đạt $E_\mathrm{x}$. Sau đó nó đi tiếp với $K - E_\mathrm{x}$, như ở @fig:frh-collision (b).

## Quãng đường tự do trung bình

Giữa hai cú va chạm, electron đi được bao xa? Hãy hình dung mỗi nguyên tử là một đĩa nhỏ diện tích $\sigma$ quay mặt về phía electron, chính là tiết diện ở @sec:rth-cross-section. Một lớp khí mỏng bề dày $\mathrm{d}x$ chứa $n\,\mathrm{d}x$ nguyên tử trên một đơn vị diện tích, với $n$ là số nguyên tử trong một đơn vị thể tích. Vậy theo @eq:rth-count với bề dày $\mathrm{d}x$, xác suất để electron va vào một nguyên tử trong lớp ấy là $n\sigma\,\mathrm{d}x$. Gọi $P(x)$ là phần electron đã đi được quãng đường $x$ mà không va chạm. Lớp khí loại đi phần $n\sigma\,\mathrm{d}x$ trong số đó, nên $\mathrm{d}P = -n\sigma P\,\mathrm{d}x$, và
$$
P(x) = e^{-x/\ell}.
$$ {#eq:frh-survival}
Các quãng đường tự do tuân theo phân bố mũ, @fig:frh-free-paths, với giá trị trung bình $\ell$ (math3:P1, Chương 6). Độ dài này là **quãng đường tự do trung bình**, và với khí lí tưởng, khi $p = nk_\mathrm{B}T$,
$$
\ell = \frac{1}{n\sigma} = \frac{k_\mathrm{B}T}{p\sigma}.
$$ {#eq:frh-free-path}
Hai kết quả này giả thiết rằng các nguyên tử nằm ngẫu nhiên và không che khuất nhau, và $\sigma$ không đổi dọc đường đi. Mỗi loại va chạm có tiết diện riêng, nên cũng có quãng đường tự do trung bình riêng. Trong chương này, $\sigma$ và $\ell$ thuộc về các va chạm kích thích của những electron có năng lượng vượt ngưỡng.

::: figure fig:frh-free-paths {fig=q1-09-free-paths width=1}
(a) Phác hoạ một electron đi qua chất khí. Mỗi bước kết thúc ở chỗ electron va vào một nguyên tử, và độ dài của bước không phụ thuộc vào các bước trước. (b) Phần electron đi được ít nhất quãng đường $x$ mà không va chạm, @eq:frh-survival. Sau một quãng đường tự do trung bình, phần ấy chỉ còn $1/e = 0{,}368$.
:::

::: example ex:frh-free-path (Electron trong hơi thuỷ ngân ở 180 °C)
Một ống chứa hơi thuỷ ngân ở $\qty{180}{°C}$. Rapior, Sengstock và Baev cho áp suất hơi bão hoà là $p = 8{,}7 \times 10^{9 - (\qty{3110}{K})/T}\ \mathrm{Pa}$, với $T$ từ $\qty{300}{K}$ đến $\qty{500}{K}$ [@rapior2006]. Họ cũng cho $\sigma = \qty{2.1e-19}{m^2}$ với các va chạm kích thích. Hãy tìm quãng đường tự do trung bình, và phần electron đi được $\qty{0.1}{mm}$ mà không kích thích nguyên tử nào.

Ở $T = \qty{453.15}{K}$, áp suất là $p = \qty{1192.5}{Pa}$, nên $n = p/(k_\mathrm{B}T) = \qty{1.906e23}{m^{-3}}$. Theo @eq:frh-free-path, $\ell = 1/(n\sigma) = \qty{2.498e-5}{m} = \qty{0.0250}{mm}$. Một catôt cách lưới $\qty{7}{mm}$ thì nằm xa cỡ 280 quãng đường tự do trung bình. Quãng $\qty{0.1}{mm}$ bằng $4{,}00\,\ell$, và theo @eq:frh-survival chỉ có $e^{-4{,}00} = 0{,}018$ số electron đi hết quãng ấy mà không kích thích nguyên tử nào.
:::

Từ $\qty{140}{°C}$ đến $\qty{200}{°C}$, áp suất hơi của thuỷ ngân tăng gấp chín lần, nên lò nung quanh ống quyết định quãng đường tự do trung bình. Khi electron đã vượt ngưỡng, nó kích thích một nguyên tử trong vòng vài phần trăm milimét. Chính sự khởi đầu đột ngột này làm dòng điện giảm tại một điện áp xác định, như Mục 2 sẽ cho thấy.

::: check chk:frh-collisions
1. Trong va chạm đàn hồi trực diện, electron trao cho một nguyên tử heli khối lượng $\qty{4.0026}{u}$ bao nhiêu phần động năng của nó?
2. Vì sao electron có $\qty{4.5}{eV}$ hầu như không mất năng lượng trong hơi thuỷ ngân, còn electron có $\qty{5}{eV}$ có thể mất phần lớn năng lượng?
3. Bạn tăng gấp đôi áp suất của một chất khí ở nhiệt độ không đổi. Quãng đường tự do trung bình thay đổi thế nào, và phần electron đi được $\qty{1}{mm}$ mà không va chạm thay đổi thế nào?
:::
