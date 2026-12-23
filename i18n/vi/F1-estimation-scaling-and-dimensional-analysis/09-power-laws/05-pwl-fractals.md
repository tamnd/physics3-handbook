---
title: Số chiều fractal
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/05-pwl-fractals.md
source_hash: "69d85b60"
translator: agent:f1
reviewed_by: ""
---

Một luật lũy thừa cũng có thể mô tả một hình dạng. Đường bờ biển của đảo Great Britain dài bao nhiêu? Câu trả lời phụ thuộc vào cây thước, và cách nó phụ thuộc là một luật lũy thừa. Số mũ của luật đó cho một loại số chiều mới.

## Độ dài của một đường bờ biển

Hãy đi dọc theo bờ biển với một cái compa có độ mở $G$. Bắt đầu ở một điểm của bờ biển, và tìm điểm tiếp theo của bờ biển ở khoảng cách $G$. Lặp lại cho đến khi bạn trở về điểm xuất phát. Độ dài $L$ là số bước nhân với $G$, cộng với bước ngắn cuối cùng.

@fig:pwl-coastline làm việc này trên đường bờ biển của hòn đảo lấy từ `coastline-gb`. Đó là một bản đồ công khai của thế giới ở tỉ lệ 1:10 triệu [@naturalearth2022]. Với $G = 160$ km, đường đi có 16 bước và $L = 2564$ km. Với $G = 10$ km, nó có 540 bước và $L = 5410$ km. Một độ mở ngắn hơn đi theo những vịnh nhỏ hơn, nên độ dài tăng khi độ mở nhỏ đi.

::: figure fig:pwl-coastline {fig=f1-09-coastline width=1}
Đường bờ biển của đảo Great Britain lấy từ `coastline-gb`, được đi bằng compa với ba độ mở $G$. Đường màu xám là đường bờ biển, và đường màu nhấn nối các bước của đường đi. Dưới mỗi bản đồ là $G$ và độ dài $L$ của đường đi.
:::

Richardson đã đo các đường bờ biển và các đường biên giới trên đất liền theo cách này. Mandelbrot nhận thấy rằng các độ dài của Richardson theo một luật lũy thừa của độ mở [@mandelbrot1967]:
$$ L(G) = C \, G^{1 - D_\text{f}} , $$ {#eq:pwl-richardson}
trong đó $C$ là một hằng số. Trên đồ thị log-log, $L$ theo $G$ là một đường thẳng có độ dốc $1 - D_\text{f}$. Với một đường cong trơn, như một đường tròn, độ dài tiến tới một giới hạn khi $G$ nhỏ đi, nên $D_\text{f} = 1$. Với một đường bờ biển, độ dài cứ tăng mãi, và $D_\text{f}$ lớn hơn 1.

Số $D_\text{f}$ là **số chiều fractal** của đường cong. Một đường cong có $1 < D_\text{f} < 2$ gồ ghề hơn một đường thẳng và không lấp đầy một diện tích. Từ dữ liệu của Richardson, Mandelbrot cho giá trị 1,25 với bờ biển phía tây của đảo Great Britain [@mandelbrot1967]. Ông cho 1,13 với bờ biển của Úc và 1,02 với bờ biển của Nam Phi.

@fig:pwl-richardson vẽ độ dài của năm đường đi, với $G$ từ 10 đến 160 km. Phép khớp bằng bình phương tối thiểu có độ dốc $-0.274 \pm 0.013$, nên $D_\text{f} = 1.27 \pm 0.01$. Giá trị đó gần với 1,25 của Mandelbrot cho bờ biển phía tây.

::: figure fig:pwl-richardson {fig=f1-09-richardson width=0.8}
Độ dài của đường đi quanh đảo Great Britain theo độ mở của compa, trên các trục logarit. Đường thẳng là phép khớp @eq:pwl-richardson bằng bình phương tối thiểu.
:::

Luật chỉ đúng giữa hai giới hạn. Bản đồ không có chi tiết nào nhỏ hơn khoảng 1 km, nên với $G$ gần 1 km, độ dài thôi tăng. Với $G$ gần kích thước của hòn đảo, một đường đi chỉ có vài bước. Khoảng từ 10 đến 160 km là một hệ số 16. Vậy một số chiều fractal cần nêu cả khoảng lẫn giá trị của nó.

## Đếm ô

Compa cần một đường mà bạn có thể đi dọc theo. Phép đếm ô dùng được cho mọi tập hợp điểm. Phủ bản đồ bằng một lưới các ô vuông cạnh $\varepsilon$, và đếm số $N$ ô vuông mà đường bờ biển chạm vào. Với một đường trơn, $N$ tăng như $1/\varepsilon$ khi $\varepsilon$ nhỏ đi. Với một diện tích, nó tăng như $1/\varepsilon^{2}$. Với một tập hợp có số chiều fractal $D_\text{f}$,
$$ N(\varepsilon) \propto \varepsilon^{-D_\text{f}} . $$ {#eq:pwl-box-count}

::: figure fig:pwl-box-count {fig=f1-09-box-count width=1 interactive=pwl-box-count}
Trái: các ô vuông cạnh 40 km mà đường bờ biển của đảo Great Britain chạm vào. Phải: số ô vuông như vậy theo cạnh của chúng, trên các trục logarit, cùng với phép khớp bằng bình phương tối thiểu. Chấm màu nhấn là lưới ở hình bên trái.
:::

Ở @fig:pwl-box-count, đường bờ biển chạm vào 134 ô vuông cạnh 40 km. Với các cạnh 10, 20, 40, 80 và 160 km, các số đếm là 677, 293, 134, 53 và 21. Phép khớp cho $D_\text{f} = 1.25 \pm 0.03$. Hai phương pháp phù hợp nhau trong phạm vi độ bất định của chúng. Năm số đếm đến từ cùng một đường bờ biển và không độc lập, nên các độ bất định này chỉ để tham khảo.

## Đường cong Koch

Một đường bờ biển gồ ghề ở nhiều thang kích thước, nhưng hình dạng của nó chỉ lặp lại theo trung bình. Một đường cong tạo bởi một quy tắc có thể lặp lại đúng hình dạng của nó. Bắt đầu với một đoạn thẳng có độ dài 1. Chia nó làm ba, và thay phần ba ở giữa bằng hai cạnh của một tam giác đều. Rồi làm như vậy với mỗi đoạn mới, lặp đi lặp lại.

::: figure fig:pwl-koch {fig=f1-09-koch width=1 interactive=pwl-koch}
Bốn bước đầu tiên của đường cong Koch. Ở mỗi bước, mỗi đoạn được chia làm ba, và phần ba ở giữa được thay bằng hai cạnh của một tam giác đều.
:::

Sau $k$ bước, đường cong có $4^{k}$ đoạn có độ dài $3^{-k}$, như ở @fig:pwl-koch. Vậy độ dài của nó là $(4/3)^{k}$, và nó tăng không giới hạn.

::: example ex:pwl-koch (Số chiều của đường cong Koch)
Tìm số chiều fractal của đường cong Koch từ @eq:pwl-richardson.

*Đường đi.* Một compa có độ mở $G = 3^{-k}$ đi từ góc này sang góc kế tiếp của đường cong ở bước $k$. Vậy $L = (4/3)^{k}$ tại $G = 3^{-k}$.

*Số mũ.* @eq:pwl-richardson với $C = 1$ đòi hỏi $(4/3)^{k} = 3^{-k(1 - D_\text{f})}$. Lấy logarit: $k \ln 4 - k \ln 3 = k (D_\text{f} - 1) \ln 3$. Vậy $D_\text{f} = \ln 4/\ln 3 = 1.26$.

*Kiểm tra.* Đếm các ô cạnh $\varepsilon = 3^{-k}$. Mỗi đoạn cần một số ô nhỏ và gần như bằng nhau, nên $N \propto 4^{k} = \varepsilon^{-\ln 4/\ln 3}$, như @eq:pwl-box-count đòi hỏi.

*Ý nghĩa.* Đường cong Koch và đường bờ biển của đảo Great Britain có số chiều gần như bằng nhau. Đường cong có số chiều đó ở mọi thang kích thước, còn đường bờ biển chỉ có nó từ khoảng 10 đến 160 km.
:::

## Khối lượng của một quả bóng giấy vo tròn

Một số chiều fractal cũng có thể liên hệ một khối lượng với một kích thước. Với một quả cầu đặc, khối lượng tăng theo lập phương của đường kính $d$. Một tờ giấy phẳng có khối lượng tăng như $d^{2}$. Vo tròn các tờ giấy có kích thước khác nhau thành các quả bóng, thì khối lượng $m$ tăng như
$$ m \propto d^{D_\text{f}} , \qquad 2 < D_\text{f} < 3 . $$ {#eq:pwl-mass-diameter}
Một quả bóng giấy vo tròn phần lớn là không khí, và một quả bóng lớn hơn có nhiều không khí hơn bên trong.

Hayase và các cộng sự đã vo tròn bằng tay các tờ giấy can và quét các quả bóng bằng tia X. Khối lượng theo kích thước của các quả bóng cho $D_\text{f} = 2.7 \pm 0.1$ [@hayase2021]. Họ cũng dẫn các công trình trước đó. Ở đó, bán kính tăng như một lũy thừa của cạnh tờ giấy, với số mũ từ 0,80 đến 0,95 [@hayase2021]. Khối lượng tăng như bình phương của cạnh, nên điều đó cho $D_\text{f} = 2/0.95$ đến $2/0.80$, tức là từ 2,1 đến 2,5. @sec:pwl-crumpled-lab đo nó với giấy của chính bạn.

::: example ex:pwl-crumpled-double (Một quả bóng có đường kính gấp đôi)
Các quả bóng giấy vo tròn theo @eq:pwl-mass-diameter với $D_\text{f} = 2.5$. Quả bóng thứ hai có đường kính gấp đôi quả thứ nhất. Nó chứa nhiều giấy hơn bao nhiêu lần?

*Tỉ số.* $m_2/m_1 = (d_2/d_1)^{D_\text{f}} = 2^{2.5} = 5.7$.

*Ý nghĩa.* Một quả cầu đặc có đường kính gấp đôi có khối lượng gấp 8 lần, và một đĩa phẳng gấp 4 lần. Quả bóng giấy vo tròn nằm giữa hai trường hợp đó, giống như số chiều của nó.
:::

::: check chk:pwl-fractals
1. Compa có độ mở 20 km cho độ dài 4608 km của đường bờ biển đảo Great Britain. Dùng $D_\text{f} = 1.27$ để ước lượng độ dài với độ mở 5 km.
2. Khi độ mở nhỏ đi, vì sao độ dài đường tròn tiến tới một giới hạn, còn độ dài đường bờ biển thì không?
3. Một quả bóng làm từ cả một tờ giấy có đường kính 60 mm. Dùng $D_\text{f} = 2.5$ để tìm đường kính của một quả bóng làm từ một phần tư tờ giấy.
:::
