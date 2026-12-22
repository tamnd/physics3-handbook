---
title: "Tần số và kích thước"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/05-scl-vibrations.md
source_hash: "6f498536"
translator: agent:f1
reviewed_by: ""
---

Vì sao chuông lớn kêu trầm còn chuông nhỏ kêu thanh? Đàn cello trầm hơn đàn violin, chó to sủa trầm hơn chó nhỏ. Phân tích thứ nguyên cho định luật của tần số, còn định luật bình phương-lập phương cho số mũ. Nhưng số mũ không giống nhau ở mọi vật.

## Một sợi dây

Bắt đầu với sợi dây dài $L$, giữ chặt hai đầu, có lực căng $F_\mathrm{T}$ và khối lượng $\mu$ trên mỗi đơn vị chiều dài. Tần số thấp nhất của dây là
$$ f = \frac{1}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:scl-string}
Phân tích thứ nguyên cho dạng $f \propto (1/L)\sqrt{F_\mathrm{T}/\mu}$, còn thừa số $\frac{1}{2}$ đến từ sóng trên dây trong tập M2 Dao động và sóng. Giờ hãy làm dây của hai nhạc cụ từ cùng vật liệu, chịu cùng ứng suất. Khi đó $F_\mathrm{T}/\mu$ là ứng suất chia cho khối lượng riêng, như nhau ở cả hai, và
$$ f \propto \frac{1}{L} . $$ {#eq:scl-string-size}
Vậy dây dài hơn thì kêu trầm hơn, miễn là vật liệu và ứng suất không đổi.

::: example ex:scl-cello (Một đàn cello và một đàn violin)
Dây đàn violin dao động trên chiều dài khoảng 33 cm, còn dây đàn cello trên khoảng 69 cm. Hãy dự đoán tỉ số cao độ của chúng, với dây cùng vật liệu và cùng ứng suất. Các dây G, D và A của cello được lên thấp hơn các dây cùng tên của violin một quãng tám. Một quãng tám là thừa số 2 về tần số.

*Dự đoán.* Theo @eq:scl-string-size, $f_\text{violin}/f_\text{cello} = 69/33 = 2.09$.

*Ý nghĩa.* Dự đoán cao hơn quãng tám 5 %. Dây của các nhạc cụ thật khác nhau về vật liệu và ứng suất, và quãng tám là một lựa chọn của người làm đàn. Đàn cello dài khoảng gấp đôi đàn violin vì các dây của nó thấp hơn một quãng tám.
:::

## Một thanh

Dây được lực căng kéo trở lại. Vậy cái gì kéo trở lại cây thước giữ ở một đầu, hay nhánh âm thoa? Cả hai đều là thanh bị uốn. Độ cứng chống uốn của vật liệu, tức suất Young $E$, kéo thanh trở lại, còn khối lượng riêng $\rho$ cho nó quán tính. Xét thanh giữ ở một đầu, dài $L$, dày $t$ theo phương uốn. Tần số thấp nhất của nó là
$$ f = 0.162\,\frac{t}{L^{2}}\sqrt{\frac{E}{\rho}} . $$ {#eq:scl-beam}
Con số 0,162 đến từ lí thuyết thanh bị uốn. Riêng phân tích thứ nguyên không cho được dạng này, vì $t$ và $L$ là hai độ dài, nên vật lí của sự uốn phải quyết định. Độ cứng ở đầu tự do tăng theo $t^{3}$ còn khối lượng tăng theo $t$, nên tần số tăng theo $\sqrt{t^{3}/t} = t$. Độ cứng giảm theo $1/L^{3}$ trong khi khối lượng tăng theo $L$, nên $f$ giảm theo $\sqrt{1/L^{4}} = 1/L^{2}$. @fig:scl-modes cho thấy hai dạng dao động.

::: figure fig:scl-modes {fig=f1-07-modes width=1 interactive=scl-ruler-modes}
Dạng dao động thấp nhất của một sợi dây được giữ ở hai đầu, và của một thanh được giữ ở một đầu. Thanh uốn với chuyển động lớn nhất ở đầu tự do. Không theo tỉ lệ.
:::

Vậy thanh có số mũ nào? Điều đó tùy cách nó lớn lên, và hai trường hợp cho hai số mũ.

- *Tỉ lệ đẳng cự.* Khi $t$ và $L$ tăng theo cùng một thừa số, $t/L^{2} \propto 1/L$, và $f \propto 1/L$ như với một sợi dây. Một quả chuông lớn cùng hình dạng kêu trầm hơn theo tỉ lệ với kích thước của nó.
- *Cùng bề dày.* Khi chỉ $L$ thay đổi, như với một cái thước mà bạn đẩy ra xa hơn khỏi mép bàn, $f \propto L^{-2}$.

::: example ex:scl-ruler-half (Một cái thước ở nửa chiều dài)
Một cái thước thép với $t = \qty{0.80}{mm}$ được giữ ở một đầu. Chiều dài tự do của nó là 10 cm. Lấy $E = \qty{200}{GPa}$ và $\rho = \qty{7900}{kg/m^3}$. Tìm tần số của nó, và tần số ở nửa chiều dài tự do.

*Ở 10 cm.* $\sqrt{E/\rho} = \qty{5032}{m/s}$, nên $f = 0.162 \times 0.00080/0.10^{2} \times 5032 = \qty{65}{Hz}$.

*Ở 5 cm.* $f \propto L^{-2}$, nên tần số cao hơn $2^{2} = 4$ lần: 260 Hz.

*Ý nghĩa.* Giảm chiều dài một nửa làm cao độ tăng hai quãng tám. Một cái thước cùng hình dạng ở nửa kích thước, tức cũng mỏng bằng một nửa, chỉ tăng một quãng tám.
:::

Các vật khác theo các định luật khác. Con lắc có $f \propto L^{-1/2}$ (Chương 4). Trên mặt nước sâu hơn nhiều so với bước sóng, tần số của sóng giảm theo nghịch đảo căn bậc hai của bước sóng. Dây đàn, quả chuông và con lắc đều dao động. Nhưng lực kéo chúng trở lại khác nhau, nên số mũ cũng khác.

::: check chk:scl-vibrations
1. Một dây đàn guitar dao động trên 65 cm ở 110 Hz. Bạn bấm dây xuống để nó dao động trên 52 cm với cùng lực căng. Tìm tần số mới.
2. Một âm thoa được làm lớn hơn 1,5 lần theo mọi độ dài. Tần số của nó thay đổi bao nhiêu lần?
3. Một cái thước được giữ ở một đầu dao động ở 80 Hz. Bạn đẩy nó ra xa hơn, đến 1,25 lần chiều dài tự do. Tìm tần số mới.
:::
