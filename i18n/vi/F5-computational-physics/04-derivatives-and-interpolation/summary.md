---
title: Tóm tắt
source: content/F5-computational-physics/04-derivatives-and-interpolation/summary.md
source_hash: "e05f916b"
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
