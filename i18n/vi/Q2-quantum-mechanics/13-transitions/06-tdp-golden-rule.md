---
title: Nhiều trạng thái cuối
source: content/Q2-quantum-mechanics/13-transitions/06-tdp-golden-rule.md
source_hash: "6084b460"
translator: agent
reviewed_by: ""
---

Hai trạng thái chuyền xác suất qua lại cho nhau. Nhưng một nguyên tử bị kích thích phát ánh sáng của nó đi, và ánh sáng ấy không quay về. Nguyên tử phân rã, và thế là hết. Cả hai tuân theo cùng một phương trình. Đường về bị lạc ở đâu? Câu trả lời nằm ở số trạng thái cuối.

## Một đám đông trạng thái cuối

Cho trạng thái đầu $\lvert i\rangle$ có năng lượng $E_i$. Nó liên kết với nhiều trạng thái cuối $\lvert k\rangle$. Các năng lượng $E_k$ của chúng nằm sát nhau, cách nhau $\varepsilon$, @fig:tdp-band-levels. Liên kết với mỗi trạng thái có cùng một độ mạnh $w = |\langle k\rvert\hat{H}'\lvert i\rangle|$. Liên kết này không đổi, không có nhịp.

::: figure fig:tdp-band-levels {fig=q2-13-band-levels width=1}
Một trạng thái đầu và một dải trạng thái cuối. (a) Các mức. Liên kết $w$ đi từ trạng thái đầu tới từng mức của dải. (b) Xác suất của mỗi trạng thái cuối sau một thời gian ngắn và sau một thời gian dài gấp ba, tính ở bậc một. Dải có 200 mức, và hình vẽ 80 mức ở giữa.
:::

Ở bậc một, mỗi trạng thái cuối đầy lên một cách độc lập. Hãy đặt $\Omega = 2w/\hbar$ và $\hbar\delta = E_i - E_k$ vào @eq:tdp-sinc. Rồi cộng mọi trạng thái cuối lại.

::: derivation der:tdp-golden (Từ một tổng tới một tốc độ)
*Cộng lại.* Xác suất đã rời trạng thái đầu là
$$ P(t) = \sum_k 4w^2\,\frac{\sin^2\bigl((E_k - E_i)t/2\hbar\bigr)}{(E_k - E_i)^2} . $$

*Đổi thành tích phân.* Các mức nằm sát nhau. Gọi $\varrho$ là số trạng thái cuối trên một đơn vị năng lượng, ở đây $\varrho = 1/\varepsilon$. Nếu cái đỉnh trùm lên nhiều mức, bạn được thay tổng bằng $\int\dots\varrho\,\mathrm{d}E$.

*Tính tích phân.* Đặt $u = (E - E_i)t/2\hbar$. Tích phân của $\sin^2u/u^2$ theo mọi $u$ là $\pi$. Vậy
$$ P(t) = 4w^2\varrho \cdot \frac{t}{2\hbar} \cdot \pi = \frac{2\pi}{\hbar}\,w^2\varrho\;t . $$
:::

Xác suất rời đi tăng *tỉ lệ với thời gian*. Với một trạng thái, xác suất tăng như $t^2$. Nhưng khi thời gian trôi, cái đỉnh hẹp dần, và ngày càng ít trạng thái tham gia. Hai hiệu ứng gộp lại cho $t$. Vậy có một *tốc độ* đều đặn, tức là một xác suất trên một đơn vị thời gian.

::: theorem thm:tdp-golden (Quy tắc vàng Fermi) {lean="none: the limit of a sum over many levels is not planned for Lean in this volume"}
Một trạng thái liên kết với một dải dày đặc các trạng thái cuối. Liên kết với một trạng thái cuối có cùng năng lượng là $w$. Trên một đơn vị năng lượng có $\varrho$ trạng thái như thế. Khi ấy hệ rời trạng thái này với tốc độ
$$ \Gamma = \frac{2\pi}{\hbar}\,w^2\,\varrho . $$ {#eq:tdp-golden}
:::

Đây là **quy tắc vàng Fermi**, và $\varrho$ là **mật độ trạng thái**. Paul Dirac tìm ra quy tắc này vào năm 1927 [@dirac1927b]. Enrico Fermi gọi nó là vàng trong các bài giảng của ông ở Chicago [@fermi1950], và cái tên ấy ở lại.

Nếu liên kết có nhịp, chỉ một điều thay đổi. Cú đẩy $W\cos\omega t$ dẫn tới những trạng thái cuối có $E_k = E_i + \hbar\omega$, và $w$ là $|W|/2$. Cú đẩy cung cấp năng lượng.

## Thử với 200 mức

Phép suy ra đã dùng bậc một, và một tổng đã được thay bằng một tích phân. Kết quả có đúng không? Máy tính giải được chính xác các phương trình cho một dải 200 mức.

::: example ex:tdp-band (Một dải 200 mức)
Một trạng thái nằm ở giữa một dải 200 mức cách nhau $\varepsilon = \qty{0.10}{\micro eV}$. Liên kết với mỗi mức là $w = \qty{0.050}{\micro eV}$. (a) Tìm tốc độ và thời gian sống. (b) Sau $\qty{4.0}{ns}$, có bao nhiêu mức nằm dưới cái đỉnh?

*(a)* $\varrho = 1/\varepsilon = \qty{1.0e7}{eV^{-1}}$. Vậy $\Gamma = 2\pi \times (\qty{5.0e-8}{eV})^2 \times \qty{1.0e7}{eV^{-1}}/(\qty{6.58e-16}{eV.s}) = \qty{2.39e8}{s^{-1}}$. Thời gian sống là $1/\Gamma = \qty{4.19}{ns}$.

*(b)* Độ rộng toàn phần của đỉnh ở nửa chiều cao vào khoảng $h/t$. Với $\qty{4.0}{ns}$, đó là $\qty{1.0}{\micro eV}$, tức là 10 mức. Một tổng theo 10 mức đã gần với một tích phân.
:::

| Thời gian | Chính xác | $e^{-\Gamma t}$ | Bậc một, $1 - \Gamma t$ |
| --- | --- | --- | --- |
| 1 ns | 0.795 | 0.788 | 0.761 |
| 2 ns | 0.625 | 0.620 | 0.523 |
| 4 ns | 0.387 | 0.385 | 0.045 |
| 8 ns | 0.148 | 0.148 | nhỏ hơn không |

: Xác suất để trạng thái đầu vẫn còn đó. {#tbl:tdp-band}

::: figure fig:tdp-band-decay {fig=q2-13-band-decay width=1 interactive=tdp-band}
Xác suất để trạng thái đầu vẫn còn đó, với dải của ví dụ. Đen: máy tính. Đỏ: $e^{-\Gamma t}$. Nét đứt: đường thẳng của bậc một. (a) 16 nanogiây đầu tiên. (b) Một thời gian dài hơn. Sau $\qty{41}{ns}$, trạng thái quay về.
:::

@tbl:tdp-band và @fig:tdp-band-decay cho thấy ba điều.

*Tốc độ thì đúng.* Lúc đầu, đường cong chính xác đi theo đường thẳng.

*Về sau đường thẳng sai, nhưng tốc độ vẫn đúng.* Trong mỗi nanogiây, cùng một phần của những gì còn lại ra đi. Vậy đường cong là một hàm mũ. @sec:tdp-decay sẽ trở lại chuyện này.

*Cuối cùng trạng thái quay về.* Sau $\qty{41}{ns}$, một phần xác suất đã trở lại trạng thái đầu. Một số hữu hạn các mức cách đều nhau buộc phải làm như thế. Tất cả các kim $e^{-iE_kt/\hbar}$ lại trùng nhau khi hai kim cạnh nhau lệch đúng một vòng, sau thời gian
$$ t_\mathrm{r} = \frac{h}{\varepsilon} . $$ {#eq:tdp-return}

Bây giờ bạn thấy đường về bị lạc ở đâu. Với một trạng thái cuối, $t_\mathrm{r}$ ngắn. Càng nhiều trạng thái cuối, chúng càng sát nhau, và ngày trở về càng muộn. Với ánh sáng trong không gian rộng mở, các mức sát nhau vô hạn, và ngày trở về không bao giờ đến. Không có gì trong các phương trình cấm nó. Chỉ là phải chờ mãi mãi.

## Khi nào bạn được dùng một tốc độ?

Một tốc độ cần ba điều:

1. *Đủ lâu.* Cái đỉnh phải hẹp hơn dải. Trong ví dụ, việc này mất khoảng $h/(\qty{20}{\micro eV}) = \qty{0.2}{ns}$.
2. *Không quá lâu.* Ngày trở về phải còn xa, $t \ll t_\mathrm{r}$.
3. *Đủ nhiều mức.* Trong suốt thời gian sống $1/\Gamma$, cả hai điều kiện đều phải đúng. Điều kiện thứ nhất đòi một dải rộng. Điều kiện thứ hai đòi $1/\Gamma \ll h/\varepsilon$. Vậy các mức phải sát nhau hơn $h\Gamma$ nhiều. Trong ví dụ, đó là $\qty{0.99}{\micro eV}$, gấp mười lần khoảng cách giữa các mức.

Nếu điều thứ ba không được thoả, sẽ không có phân rã nào cả. Hai mức là trường hợp cực đoan, và bạn trở lại với @sec:tdp-two-states.

::: example ex:tdp-wire (Một electron rò vào sợi dây)
Một electron ở trong một cái hộp nhỏ bên cạnh một sợi dây mảnh. Nó có năng lượng $\qty{0.10}{eV}$, tính từ đáy của dây. Dây có chiều dài $L = \qty{1.0}{mm}$. Liên kết với mỗi trạng thái của dây là $w = \qty{0.32}{\micro eV}$. (a) Dây có bao nhiêu trạng thái trên một electronvôn? (b) Electron ở lại trong hộp bao lâu? (c) Dây dài gấp đôi. Điều gì thay đổi?

*(a)* Các trạng thái của dây là sóng dừng với $k = n\pi/L$. Một bước của $n$ làm năng lượng thay đổi $\varepsilon = \hbar v\pi/L$, trong đó $v$ là tốc độ của electron. Với $\qty{0.10}{eV}$, tốc độ này là $v = \qty{1.88e5}{m/s}$. Vậy $\varepsilon = \qty{0.39}{\micro eV}$ và $\varrho = \qty{2.6e6}{eV^{-1}}$. (Ta không kể đến spin, vì liên kết không quay nó.)

*(b)* $\Gamma = 2\pi w^2\varrho/\hbar = \qty{2.5e9}{s^{-1}}$. Electron ở lại khoảng $\qty{0.40}{ns}$.

*(c)* Bây giờ mỗi trạng thái của dây trải ra trên chiều dài gấp đôi. Bình phương của nó ở chỗ cái hộp còn một nửa, nên $w^2$ còn một nửa. Nhưng số trạng thái trên một đơn vị năng lượng tăng gấp đôi. Tốc độ vẫn như cũ. Phải như vậy thôi: electron trong hộp không thể biết sợi dây dài bao nhiêu.

*Đọc kết quả.* Hãy nhìn thời gian trở về, $h/\varepsilon = \qty{11}{ns}$. Nó bằng $2L/v$. Đó là thời gian electron cần để chạy tới đầu kia của dây rồi quay lại. Nếu dây quá ngắn, electron trở về trước khi nó kịp rời đi hẳn. Khi ấy không có tốc độ nào cả.
:::

::: check chk:tdp-golden-rule
1. Bạn làm liên kết mạnh gấp ba. Tốc độ và thời gian sống thay đổi ra sao?
2. Khoảng cách giữa các mức của một dải còn một nửa, và liên kết với mỗi mức vẫn như cũ. Tốc độ thay đổi ra sao?
3. Một trạng thái liên kết với 5 mức. Bạn có chờ đợi một sự phân rã theo hàm mũ không?
:::
