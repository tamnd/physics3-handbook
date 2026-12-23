---
title: Tính đối xứng và các mode
source: content/M2-oscillations-and-waves/05-many-oscillators/05-chn-symmetry.md
source_hash: "da813f79"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy lấy một chiếc vòng tay xâu các hạt giống nhau và xoay nó đi một hạt. Chiếc vòng trông vẫn như cũ, và không ai biết bạn đã xoay nó. Một hàng hạt thẳng chỉ trông như cũ khi bạn lật đầu thành đuôi. Chương 4 đã dùng một tính đối xứng như vậy để tìm hai mode của hai vật nặng bằng nhau, trước mọi phép tính đại số. Trong mục này, ta tìm các mode của một chuỗi và của một vòng từ các tính đối xứng của chúng. Sau đó ta xét một chuỗi gồm hai loại vật nặng.

## Đối xứng gương

Lật chuỗi đầu thành đuôi: vật $j$ đến vị trí của vật $N + 1 - j$. Một chuỗi đều có hai đầu cố định trông vẫn như cũ sau khi lật, nên mỗi mode phải biến thành chính nó, hoặc chính nó với dấu đổi ngược. @eq:chn-sine-shape cho biết trường hợp nào:
$$ u_{n,N+1-j} = \sin\left(n\pi - \frac{jn\pi}{N + 1}\right) = (-1)^{n+1}\,u_{nj}. $$ {#eq:chn-mirror}
Các mode lẻ, $n = 1, 3, 5, \dots$, là [đối xứng]{.idx key="mode!đối xứng"}: hai nửa chuỗi chuyển động như [ảnh qua gương]{.idx key="đối xứng gương"} của nhau. Các mode chẵn là [phản đối xứng]{.idx key="mode!phản đối xứng"}: mỗi vật chuyển động ngược chiều với vật đối xứng gương của nó, và với $N$ lẻ, vật giữa đứng yên. @fig:chn-mirror cho thấy hai loại này.

::: figure fig:chn-mirror {fig=m2-05-mirror width=1}
Các mode của một chuỗi năm vật nặng, với đường gương nét đứt đi qua vật giữa. Các mode 1, 3 và 5 (hàng trên) đối xứng qua đường này. Các mode 2 và 4 (hàng dưới) phản đối xứng, và vật giữa đứng yên.
:::

Một cách bắt đầu đối xứng qua điểm giữa không có phần nào trong các mode phản đối xứng, vì mỗi số hạng của @eq:chn-coefficients triệt tiêu với số hạng đối xứng gương của nó. Đó là lí do @ex:chn-middle không có mode chẵn. Điều ngược lại cũng đúng: một cách bắt đầu phản đối xứng chỉ kích thích các mode chẵn. Nhờ một tính đối xứng, khối lượng tính toán giảm một nửa, điều này đáng kể với máy tính khi $N$ lớn.

## Một vòng vật nặng

Nối vật cuối của một chuỗi với vật đầu bằng thêm một lò xo, và uốn chuỗi thành một [vòng]{.idx key="vòng vật nặng"}, như trong @fig:chn-ring. Vòng có $N$ vật và $N$ lò xo, và không có đầu. Vật $N + 1$ lại là vật 1, nên điều kiện biên của vòng là
$$ y_{j+N} = y_j. $$ {#eq:chn-ring}
Vòng trông vẫn như cũ sau khi quay đi một vật. Các mode của nó có thể truyền quanh vòng mà không đổi dạng. Thử một [sóng chạy]{.idx} $y_j = A\cos(\omega t - kja)$. Các bước giống như trong @der:chn-sine-modes, với tổng của hai hàm côsin, lại cho hệ thức tán sắc @eq:chn-dispersion. Điều kiện @eq:chn-ring đòi hỏi $kNa$ là một số nguyên vòng quay, nên
$$ k = \frac{2\pi p}{Na}, \qquad p = 0, \pm1, \pm2, \dots $$
với $-N/2 < p \le N/2$ do sự chồng phổ. Sóng có $p > 0$ truyền theo một chiều, và sóng có $-p$ truyền theo chiều kia với cùng tần số. Vậy hầu hết các tần số của một vòng thuộc về hai mode. Hai sóng truyền ngược chiều nhau cộng lại thành một [sóng dừng]{.idx}, nên vòng cũng có các mode dừng. Mode $p = 0$ có $\omega = 0$: cả vòng quay, và không lò xo nào bị giãn.

::: figure fig:chn-ring {fig=m2-05-ring width=1}
(a) Một vòng tám vật nối với nhau bằng tám lò xo, với một mode chạy có $p = 1$ tại một thời điểm. Các mũi tên là các độ dịch chuyển dọc theo vòng, và dạng này chuyển động quanh vòng mà không đổi dạng. (b) Các mode của vòng trên hệ thức tán sắc, tại $ka = 2\pi p/8$ với $p = -3$ đến 4. Mỗi tần số trừ 0 và $2\omega_0$ có hai mode.
:::

Vòng là mô hình của một tinh thể dài trong đó không nguyên tử nào ở đầu. Tập C1 Vật lí chất rắn dùng nó cho một tinh thể gồm $10^{23}$ nguyên tử, khi đó hai đầu ít quan trọng.

## Hai loại vật nặng

Một [tinh thể muối]{.idx key="tinh thể!hai loại nguyên tử"} có hai loại nguyên tử. Mô hình của nó trên một đường thẳng là một chuỗi gồm các vật nặng $m$ và $2m$ xen kẽ, nối với nhau bằng các lò xo giống nhau $\kappa$. Phần nhỏ nhất lặp lại bây giờ là một ô gồm hai vật, có chiều dài $2a$. Chương trình `chain` tìm các mode của một vòng gồm 20 ô như vậy. Chúng nằm trên hai đường cong, hai nhánh của @fig:chn-diatomic.

Trên nhánh dưới, ở $k$ nhỏ, hai loại vật chuyển động cùng nhau, và nhánh này bắt đầu bằng đường thẳng của các sóng dài. Trên nhánh trên, hai vật của mỗi ô chuyển động ngược chiều nhau. Giữa hai nhánh là một [khe]{.idx key="khe tần số"}, từ $\omega_0$ đến $1.414\,\omega_0$, nơi chuỗi không có mode nào, và nhánh trên kết thúc tại $1.732\,\omega_0$. Dao động do một lực cưỡng bức có tần số trong khe gây ra không truyền đi, giống như khi tần số ở trên tần số cắt của @sec:chn-dispersion. Tập C1 Vật lí chất rắn suy ra hai nhánh và đo chúng trong các tinh thể thật.

::: figure fig:chn-diatomic {fig=m2-05-diatomic width=0.85}
Hai nhánh của một chuỗi gồm các vật nặng $m$ và $2m$ xen kẽ, với chiều dài ô $2a$, từ chương trình `chain`. Các chấm là 40 mode của một vòng 20 ô. Dải tô màu từ $\omega_0$ đến $1.414\,\omega_0$ không có mode nào. Đường cong nét đứt là chuỗi đều gồm các vật nặng $m$, để so sánh.
:::

::: check chk:chn-symmetry
(a) Một chuỗi sáu vật nặng bắt đầu với $y_1 = -y_6$, $y_2 = -y_5$, $y_3 = -y_4$, tất cả đều đứng yên. Những mode nào tham gia? (b) Một vòng sáu vật có các giá trị $ka$ nào? Nó có bao nhiêu tần số khác nhau?
:::
