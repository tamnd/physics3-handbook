---
title: "Tần số và kích thước"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/05-scl-vibrations.md
source_hash: "4204206d"
translator: agent:f1
reviewed_by: ""
---

Một quả chuông lớn kêu trầm, còn một quả chuông nhỏ kêu cao. Đàn cello kêu trầm hơn đàn violin, và một con chó lớn sủa trầm hơn một con chó nhỏ. Phân tích thứ nguyên cho định luật của tần số, và định luật bình phương-lập phương cho số mũ của nó. Số mũ không như nhau với mọi vật.

## Một sợi dây

Một sợi dây có chiều dài $L$, được giữ ở hai đầu, có lực căng $F_\mathrm{T}$ và khối lượng $\mu$ trên mỗi đơn vị chiều dài. Tần số thấp nhất của nó là
$$ f = \frac{1}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:scl-string}
Phân tích thứ nguyên cho dạng $f \propto (1/L)\sqrt{F_\mathrm{T}/\mu}$, và M2 Dao động và sóng cho thừa số $\frac{1}{2}$ từ các sóng trên dây. Nếu dây của hai nhạc cụ làm từ cùng một vật liệu và chịu cùng một ứng suất, thì $F_\mathrm{T}/\mu$ là ứng suất chia cho khối lượng riêng, và nó như nhau. Khi đó
$$ f \propto \frac{1}{L} . $$ {#eq:scl-string-size}
Định luật đúng cho các dây cùng một vật liệu ở cùng một ứng suất.

::: example ex:scl-cello (Một đàn cello và một đàn violin)
Dây của một đàn violin dao động trên một chiều dài khoảng 33 cm, còn dây của một đàn cello trên khoảng 69 cm. Hãy dự đoán tỉ số giữa cao độ của chúng, với các dây cùng một vật liệu ở cùng một ứng suất. Các dây G, D và A của đàn cello được lên thấp hơn một quãng tám, tức một thừa số 2 về tần số, so với các dây cùng tên của đàn violin.

*Dự đoán.* Theo @eq:scl-string-size, $f_\text{violin}/f_\text{cello} = 69/33 = 2.09$.

*Ý nghĩa.* Dự đoán cao hơn quãng tám 5 %. Dây của các nhạc cụ thật khác nhau về vật liệu và ứng suất, và quãng tám là một lựa chọn của người làm đàn. Đàn cello dài khoảng gấp đôi đàn violin vì các dây của nó thấp hơn một quãng tám.
:::

## Một thanh

Một cái thước được giữ ở một đầu, hay nhánh của một âm thoa, là một thanh bị uốn. Độ cứng của vật liệu chống lại sự uốn, tức suất Young $E$, kéo nó trở lại, và khối lượng riêng $\rho$ cho nó quán tính. Với một thanh được giữ ở một đầu, có bề dày $t$ theo phương uốn và chiều dài $L$, tần số thấp nhất là
$$ f = 0.162\,\frac{t}{L^{2}}\sqrt{\frac{E}{\rho}} . $$ {#eq:scl-beam}
Lí thuyết về thanh bị uốn cho con số 0,162. Phân tích thứ nguyên tự nó không cho dạng này, vì $t$ và $L$ là hai độ dài. Vật lí của sự uốn thì cho dạng này. Độ cứng của một thanh ở đầu tự do của nó tăng theo $t^{3}$, và khối lượng của nó tăng theo $t$, nên tần số tăng theo $\sqrt{t^{3}/t} = t$. Độ cứng giảm theo $1/L^{3}$ và khối lượng tăng theo $L$, nên $f$ giảm theo $\sqrt{1/L^{4}} = 1/L^{2}$. @fig:scl-modes cho thấy hai dạng dao động.

::: figure fig:scl-modes {fig=f1-07-modes width=1 interactive=scl-ruler-modes}
Dạng dao động thấp nhất của một sợi dây được giữ ở hai đầu, và của một thanh được giữ ở một đầu. Thanh uốn với chuyển động lớn nhất ở đầu tự do. Không theo tỉ lệ.
:::

Hai trường hợp cho hai số mũ.

- *Tỉ lệ đẳng cự.* Khi $t$ và $L$ tăng theo cùng một thừa số, $t/L^{2} \propto 1/L$, và $f \propto 1/L$ như với một sợi dây. Một quả chuông lớn cùng hình dạng kêu trầm hơn theo tỉ lệ với kích thước của nó.
- *Cùng bề dày.* Khi chỉ $L$ thay đổi, như với một cái thước mà bạn đẩy ra xa hơn khỏi mép bàn, $f \propto L^{-2}$.

::: example ex:scl-ruler-half (Một cái thước ở nửa chiều dài)
Một cái thước thép với $t = \qty{0.80}{mm}$ được giữ ở một đầu. Chiều dài tự do của nó là 10 cm. Lấy $E = \qty{200}{GPa}$ và $\rho = \qty{7900}{kg/m^3}$. Tìm tần số của nó, và tần số ở nửa chiều dài tự do.

*Ở 10 cm.* $\sqrt{E/\rho} = \qty{5032}{m/s}$, nên $f = 0.162 \times 0.00080/0.10^{2} \times 5032 = \qty{65}{Hz}$.

*Ở 5 cm.* $f \propto L^{-2}$, nên tần số cao hơn $2^{2} = 4$ lần: 260 Hz.

*Ý nghĩa.* Giảm chiều dài một nửa làm cao độ tăng hai quãng tám. Một cái thước cùng hình dạng ở nửa kích thước, tức cũng mỏng bằng một nửa, chỉ tăng một quãng tám.
:::

Các vật khác tuân theo các định luật khác. Một con lắc có $f \propto L^{-1/2}$ (Chương 4). Với sóng trên mặt nước sâu hơn nhiều so với bước sóng, tần số giảm theo nghịch đảo của căn bậc hai của bước sóng. Một sợi dây, một quả chuông và một con lắc đều dao động, nhưng các lực kéo chúng trở lại khác nhau, và các số mũ cũng vậy.

::: check chk:scl-vibrations
1. Một dây đàn guitar dao động trên 65 cm ở 110 Hz. Bạn bấm dây xuống để nó dao động trên 52 cm với cùng lực căng. Tìm tần số mới.
2. Một âm thoa được làm lớn hơn 1,5 lần theo mọi độ dài. Tần số của nó thay đổi bao nhiêu lần?
3. Một cái thước được giữ ở một đầu dao động ở 80 Hz. Bạn đẩy nó ra xa hơn, đến 1,25 lần chiều dài tự do. Tìm tần số mới.
:::
