---
title: Tóm tắt
source: content/F5-computational-physics/04-derivatives-and-interpolation/summary.md
source_hash: "1f02c73a"
translator: agent
reviewed_by: ""
---

- Số liệu cuộc chạy 100 m của Bolt ở Berlin năm 2009 cho các thời điểm ở những mốc 10 m, không cho tốc độ của anh. Tốc độ trung bình trên mỗi đoạn 10 m là một thương sai phân. Với 0,02 s ở mỗi thời điểm, nó có độ bất định khoảng 0,4 m/s gần tốc độ cao nhất. Một đoạn ngắn hơn sẽ làm độ bất định lớn hơn.
- Sai phân tiến @eq:drv-forward, sai phân lùi @eq:drv-backward và sai phân trung tâm @eq:drv-central là hệ số góc của các cát tuyến. Trung bình của sai phân tiến và sai phân lùi là sai phân trung tâm.
- Định lí Taylor cho sai số của chúng. Nếu $f''$ liên tục trên khoảng được dùng, sai số tiến là $h f''(\xi)/2$, @eq:drv-forward-error, bậc 1. Nếu $f'''$ liên tục, sai số trung tâm là $h^2 f'''(\xi)/6$, @eq:drv-central-error, bậc 2. Không có các đạo hàm đó thì bậc có thể giảm, như với $x\lvert x \rvert$ tại 0.
- Sai phân trung tâm cấp hai @eq:drv-second ước lượng $f''$ với sai số $h^2 f''''(\xi)/12$, nếu $f''''$ liên tục.
- Với hàm sin tại 1, các sai số tuân theo những quy luật này cho tới khoảng $h = 10^{-7}$ với sai phân tiến và $10^{-4}$ với sai phân trung tâm. Dưới mức đó, chúng tăng khi bước nhỏ đi.
- Số liệu cho $t(x)$, nên tốc độ là $1/(\mathrm{d}t/\mathrm{d}x)$. Ở mốc 50 m, ba thương cho $12{,}20 \pm 0{,}42$; $12{,}05 \pm 0{,}41$ và $12{,}12 \pm 0{,}21$ m/s. Một độ lệch chung của mọi thời điểm triệt tiêu trong mọi hiệu.
- Tốc độ tiến và tốc độ lùi dùng chung thời điểm ở mốc 50 m và có hệ số tương quan $-1/2$. Trung bình của chúng có độ bất định 0,21 m/s, chứ không phải 0,29 m/s như khi hai tốc độ độc lập.
- Mỗi giá trị của $f$ mang sai số làm tròn tới $\epsilon_\mathrm{m}\lvert f \rvert/2$. Một sai phân giữ lại các sai số này và chia chúng cho bước. Từ đó ta có các cận @eq:drv-forward-bound và @eq:drv-central-bound, mỗi cận gồm một số hạng cắt cụt và một số hạng làm tròn.
- Các cận nhỏ nhất tại các bước tốt nhất @eq:drv-forward-best và @eq:drv-central-best. Với hàm sin tại 1, chúng là $2{,}11 \times 10^{-8}$ và $8{,}03 \times 10^{-6}$, với sai số không quá $1{,}77 \times 10^{-8}$ và $1{,}74 \times 10^{-11}$. Sai phân tiến tốt nhất có khoảng một nửa số chữ số của một số `float64`, sai phân trung tâm tốt nhất có khoảng hai phần ba.
- Dưới bước tốt nhất, sai số không dự đoán được, chỉ bị chặn. Hai hàm sin cho sai số khác nhau ở cùng một bước nhỏ, và cả hai đều nằm trong cận.
- Nếu $f$ biến đổi trên một thang khoảng 1, các bước tốt nhất gần $\sqrt{\epsilon_\mathrm{m}}$ và $\epsilon_\mathrm{m}^{1/3}$, và chúng tỉ lệ với độ lớn của $x$ và của $f$. Mã chia cho `xp - x`, đại lượng chính xác theo bổ đề Sterbenz khi $0 < h \le x$.
- Sai phân trung tâm có sai số chỉ gồm các lũy thừa chẵn của $h$, @eq:drv-even, nếu $f$ có đủ đạo hàm liên tục. Phép ngoại suy Richardson @eq:drv-richardson-step khử số hạng chứa $h^2$, và bảng @eq:drv-richardson-table khử thêm một lũy thừa chẵn ở mỗi cột.
- Với hàm sin tại 1, năm hàng bắt đầu từ $h = 0{,}4$ đạt sai số hai khoảng cách giữa các số dấu phẩy động. Không bước nào trong đó nhỏ hơn 0,025. Mỗi cột khuếch đại sai số làm tròn nhiều nhất $(4^j + 1)/(4^j - 1)$ lần.
- Ba kết quả ở các bước $h$, $h/2$ và $h/4$ cho bậc @eq:drv-order, và cho sai số của kết quả cuối là $(b - c)/(2^p - 1)$. Bậc là phép thử đầu tiên cho đoạn mã mới tính đạo hàm.
- Trên các thời điểm qua mốc, một bước ngoại suy Richardson dịch tốc độ ở mốc 50 m từ 12,12 lên 12,15 m/s. Nó cũng làm độ bất định tăng từ 0,21 lên 0,28 m/s. Trên số liệu có nhiễu, nó chủ yếu khuếch đại nhiễu.

- Qua $n + 1$ nút phân biệt có đúng một đa thức bậc không quá $n$, @eq:drv-lagrange. Nếu $f$ có các đạo hàm liên tục tới cấp $n + 1$, sai số của nó là @eq:drv-interp-error. Đó là một đạo hàm của $f$ chia cho $(n + 1)!$, nhân với tích nút $w$.
- Trên các nút cách đều, các đa thức đi qua hàm Runge $1/(1 + 25x^2)$ phân kì gần hai đầu. Với 21 nút, sai số lớn nhất là 60. Các đạo hàm cấp cao tăng như $5^{n+1}$, và với 11 nút, $\lvert w \rvert$ gần hai đầu gấp 87 lần ở giữa.
- Các nút Chebyshev @eq:drv-chebyshev cho $\lvert w \rvert \le 2^{-n}$ trên $[-1; 1]$, giá trị lớn nhất nhỏ nhất có thể. Trên các nút đó, sai số với hàm Runge giảm từ 0,40 với 5 nút xuống 0,015 với 21 nút. Chúng chỉ giúp được khi bạn chọn được chỗ lấy mẫu.
- Một spline bậc ba tự nhiên nối các đa thức bậc ba @eq:drv-spline-piece với đạo hàm cấp một và cấp hai liên tục, và $s'' = 0$ ở hai đầu. Các đạo hàm cấp hai của nó là nghiệm của hệ ba đường chéo @eq:drv-spline-system, giải trong thời gian tỉ lệ với $n$. Giả sử $f$ có các đạo hàm liên tục tới cấp bốn và thỏa mãn các điều kiện biên. Khi đó sai số giảm như $h^4$, còn sai số của hệ số góc giảm như $h^3$. Một điều kiện biên sai làm hỏng cả hai gần hai đầu.
- Một spline qua các mốc thời gian của Bolt đặt tốc độ cao nhất của anh là 12,37 m/s tại 64,6 m. Điểm tại 0 m, nơi anh xuất phát từ trạng thái nghỉ, gây ra một chỗ trũng giả gần 25 m. Hệ số góc của một spline là một tổng có trọng số của các thời điểm, với độ bất định @eq:drv-spline-u. Nó bằng 0,35 m/s tại 50 m và 0,56 m/s tại đỉnh. Các mốc thời gian không thể định vị đỉnh giữa hai vạch.
- Nhiễu độc lập $\sigma$ trên các số đọc cho sai phân trung tâm nhiễu $\sigma/(\sqrt2\,h)$ và sai phân cấp hai nhiễu $\sqrt6\,\sigma/h^2$, @eq:drv-noise. Bước tốt nhất cho hệ số góc, @eq:drv-noisy-step, tăng như $\sigma^{1/3}$. Với lò xo mô phỏng, bước đó là 0,044 s. Bước 0,04 s cho sai số 0,019 m/s, so với 0,065 m/s ở 0,01 s.
- Hệ số góc của đường thẳng bình phương tối thiểu qua $2m + 1$ số đọc, @eq:drv-line-slope, dùng mọi số đọc. Nhiễu của nó giảm như $m^{-3/2}$ và sai số cắt cụt của nó là @eq:drv-line-bias. Qua 13 số đọc, nó giảm một nửa sai số của sai phân trung tâm tốt nhất. Đó là bộ lọc Savitzky-Golay đơn giản nhất.
- Trong bài thực hành, các số đọc mô phỏng của một chiếc điện thoại bị đẩy trên mặt bàn có nhiễu 0,0314 m/s². Nhiễu của độ giật theo đúng $\sigma/(\sqrt2\,h)$ trong phạm vi 4 phần trăm ở ba bước. Lúc dừng, gia tốc nhảy bậc, và sai phân tăng như $1/h$ mà không hội tụ.
- Gia tốc hãm $2{,}451$ m/s² và thời gian trượt cho tốc độ $v_\mathrm{p} = 1{,}140 \pm 0{,}010$ m/s khi bắt đầu trượt. Quãng trượt dài $0{,}265 \pm 0{,}005$ m. Với 0,363 m của thước, còn lại 0,098 m cho cú đẩy, nằm trong khoảng mà các tốc độ cho phép.
- Bằng chứng trong chương bác bỏ ba quan niệm sai. Bước nhỏ hơn không phải lúc nào cũng tốt hơn, và đa thức qua nhiều điểm hơn không nhất thiết khớp hơn. Đạo hàm của số liệu kém chắc chắn hơn chính số liệu.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | bước của một sai phân | @sec:drv-differences |
| $D_+$, $D_-$, $D_0$ | sai phân tiến, lùi và trung tâm | @sec:drv-differences |
| $D^2$ | sai phân trung tâm cấp hai | @sec:drv-differences |
| $\xi$ | một điểm giữa các nút trong phần dư Taylor | @sec:drv-differences |
| $p$ | bậc của một phương pháp | @sec:drv-differences |
| $v$ | tốc độ của vận động viên | @sec:drv-differences |
| $u(t)$ | độ bất định chuẩn của một thời điểm qua mốc | @sec:drv-differences |
| $E_+$, $E_0$ | các cận của sai số của sai phân tiến và sai phân trung tâm | @sec:drv-best-step |
| $h_+$, $h_0$ | các bước tốt nhất của sai phân tiến và sai phân trung tâm | @sec:drv-best-step |
| $c_j$ | hằng số của số hạng chứa $h^{2j}$ trong sai số trung tâm | @sec:drv-richardson |
| $T_{i,j}$ | phần tử ở hàng $i$ và cột $j$ của bảng Richardson | @sec:drv-richardson |
| $L_j$ | đa thức Lagrange của nút $j$ | @sec:drv-interpolation |
| $w$ | tích nút $\prod_j (x - x_j)$ | @sec:drv-interpolation |
| $m_i$ | đạo hàm cấp hai của một spline tại nút $i$ | @sec:drv-interpolation |
| $w_j$ | trọng số của giá trị tại nút $j$ trong hệ số góc của một spline | @sec:drv-interpolation |
| $\sigma$ | độ lệch chuẩn của nhiễu của một số đọc | @sec:drv-noisy-data |
| $h_\sigma$ | bước tốt nhất của sai phân trung tâm với các số đọc có nhiễu | @sec:drv-noisy-data |
| $\hat b$ | hệ số góc của đường thẳng bình phương tối thiểu qua một cửa sổ | @sec:drv-noisy-data |
| $a_\mathrm{f}$ | gia tốc hãm của điện thoại do ma sát | @sec:drv-phone-lab |
| $v_\mathrm{p}$ | tốc độ của điện thoại khi bắt đầu trượt | @sec:drv-phone-lab |
| $t_\mathrm{p}$, $t_\mathrm{s}$ | thời điểm bắt đầu trượt và thời điểm dừng | @sec:drv-phone-lab |
