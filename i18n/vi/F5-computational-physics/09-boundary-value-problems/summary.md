---
title: Tóm tắt
source: content/F5-computational-physics/09-boundary-value-problems/summary.md
source_hash: "b83c8887"
translator: agent
reviewed_by: ""
---

- Một LED xanh lam tạo ra ánh sáng trong một giếng lượng tử InGaN dày vài nanômét. Lớp này lớn lên trên GaN trong trạng thái bị nén, và một điện trường khoảng 1,2 MV/cm làm đáy của nó nghiêng 0,36 eV trên 3 nm. Các mức của giếng nghiêng không có công thức.
- Phương trình Schrödinger @eq:bvp-schrodinger cho một điều kiện ở mỗi đầu, và một năng lượng phải được tìm cùng với nghiệm. Một bài toán có điều kiện ở cả hai đầu là một bài toán giá trị biên. Một bài toán chỉ có nghiệm với những giá trị đặc biệt của một con số là một bài toán giá trị riêng.
- Phương pháp bắn đoán giá trị đầu còn thiếu, đi từng bước tới đầu xa bằng Runge-Kutta, rồi chỉnh giá trị đoán cho đến khi độ lệch @eq:bvp-miss bằng không. Mỗi giá trị của độ lệch tốn cả một phát bắn, nên phương pháp dây cung, vốn không cần đạo hàm, hợp với nó.
- Với sợi cáp @eq:bvp-cable giữa hai cột cách nhau 300 m, độ lệch gần như là một đường thẳng theo hệ số góc. Phương pháp dây cung tới gần đích trong phạm vi 15 cm sau một bước, và đạt mười hai chữ số sau năm bước. Hệ số góc khớp với đường dây xích @eq:bvp-catenary, và độ võng 7,5063 m lớn hơn độ võng của parabol 6 mm.
- Một phương trình tuyến tính như phương trình của hộp @eq:bvp-box có thể bắt đầu với hệ số góc bất kì, vì hệ số góc chỉ làm phát bắn to hay nhỏ đi theo một tỉ lệ. Khi đó ẩn là năng lượng, và các mức là các không điểm của độ lệch như một hàm của $\varepsilon$. `Levels` tìm khoảng chứa mỗi lần đổi dấu rồi chia đôi khoảng ấy. Với Runge-Kutta, sai số của một mức giảm 16 lần khi bước giảm một nửa.
- Trong giếng điều hoà @eq:bvp-harmonic, phát bắn tăng như $e^{x^2/2}$ sau điểm quay lui, trừ khi năng lượng đúng tuyệt đối, và độ lệch lên tới hàng triệu. Dấu của nó vẫn đổi ở mỗi mức, nên `Levels` tìm được 1, 3, 5 và 7 trong phạm vi $2 \times 10^{-8}$. Một phát bắn bắt đầu sâu trong vùng cấm tự chọn lấy cái đuôi tắt dần.
- Sai phân hữu hạn đặt một phương trình tại mỗi điểm của lưới. Với thanh tản nhiệt @eq:bvp-fin, các hàng @eq:bvp-fin-row tạo thành một hệ ba đường chéo mà phép khử giải với khoảng $8n$ phép tính, không cần đổi hàng. Một điểm ảo ở bên kia đầu mút biến điều kiện về hệ số góc thành một sai phân trung tâm.
- Với điểm ảo, sai số ở đầu mút giảm như $h^2$: mỗi lần $n$ tăng gấp đôi, sai số được chia cho 4,000. Các hàng lệch khỏi không một lượng $h^4\theta''''/12$, lượng này tác dụng như một nguồn nhiệt cỡ $h^2$ dọc theo thanh. Chỉ một hàng cấp một ở đầu mút cũng làm sai số của toàn bộ nghiệm chỉ còn bậc $h$, 0,185 K với $n = 10$.
- Sai số xuống tới $1{,}8 \times 10^{-8}$ K ở $n = 1000$. Với nhiều khoảng hơn, đường chéo $2 + \mu^2h^2$ giữ được ít chữ số hơn của $\mu^2h^2$, phần mang nội dung vật lí. Ở $n = 10^6$, phần được lưu sai 0,08 phần trăm, và theo @eq:bvp-fin-sensitivity điều đó làm đầu mút ấm hơn $1{,}5 \times 10^{-3}$ K, đúng như số in ra.
- Trên một lưới, $-\psi'' = \lambda\psi$ trở thành bài toán giá trị riêng của một ma trận ba đường chéo đối xứng @eq:bvp-box-grid. Với hộp, các vectơ riêng của nó là các hàm sin lấy mẫu, và các giá trị riêng @eq:bvp-box-exact đều nằm dưới các giá trị thật và dưới $4/h^2$.
- Với 10 điểm, mức thấp nhất của hộp thấp hơn 0,7 phần trăm, còn mức thứ mười chưa tới một nửa giá trị thật. Chỉ những mức có nhiều điểm trên một bước sóng là đúng. Sai số của một mức thấp vào khoảng $-(k\pi)^4h^2/12$, @eq:bvp-box-error, và giảm 4 lần khi bước giảm một nửa, còn phương pháp bắn với Runge-Kutta sai về phía trên và giảm như $h^4$.
- Theo định luật quán tính Sylvester, các phần tử trụ @eq:bvp-pivots của $\mathsf{A} - x\mathsf{I}$, khử không đổi hàng, có số phần tử âm bằng số giá trị riêng nhỏ hơn $x$. Một lần đếm tốn khoảng $4N$ phép tính, và phương pháp chia đôi bắt đầu từ khoảng chứa Gershgorin tìm được bất kì giá trị riêng nào sau khoảng 60 lần đếm. Sau đó phép lặp nghịch đảo cho vectơ riêng của nó, và vectơ riêng thứ $k$ đổi dấu $k$ lần.
- Trên 3999 điểm từ $-10$ đến 10 nm, giếng mô hình khi không có điện trường có các mức ở $-0{,}3896$ và $-0{,}1048$ eV, cao hơn điều kiện khớp của Chương 3 lần lượt 0,2 và 0,7 meV. Các bước nhảy của $V$ ở hai thành giếng làm sai số chỉ giảm như $h$.
- Trong điện trường 1,2 MV/cm, mức dưới giảm 16,8 meV xuống $-0{,}4063$ eV, còn mức trên tăng lên $-0{,}0954$ eV. Giá trị riêng kế tiếp, 0,0250 eV, là một sóng dừng giữa hai đầu lưới và dịch chuyển theo chúng. Các mức liên kết tắt dần trong nhiều nhất 1,5 nm và không dịch chuyển theo hai đầu lưới.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\psi$ | hàm sóng | @sec:bvp-shooting |
| $V$ | thế năng của electron | @sec:bvp-shooting |
| $E$ | năng lượng của một mức | @sec:bvp-shooting |
| $y$ | độ cao của sợi cáp | @sec:bvp-shooting |
| $T_\mathrm{H}$ | thành phần nằm ngang của lực căng sợi cáp | @sec:bvp-shooting |
| $w$ | trọng lượng của sợi cáp trên mỗi mét | @sec:bvp-shooting |
| $k$ | với sợi cáp, $w/T_\mathrm{H}$; với thanh, hệ số dẫn nhiệt; trong @sec:bvp-eigen, số thứ tự của một mức | @sec:bvp-shooting |
| $L$ | chiều dài của nhịp cáp, của hộp hoặc của thanh | @sec:bvp-shooting |
| $s$ | hệ số góc ở đầu một phát bắn | @sec:bvp-shooting |
| $m$ | độ lệch, giá trị ở đầu xa như một hàm của giá trị đoán | @sec:bvp-shooting |
| $\varepsilon$ | năng lượng theo đơn vị của hộp hoặc của giếng điều hoà | @sec:bvp-shooting |
| $\theta$ | nhiệt độ của thanh cao hơn nhiệt độ không khí | @sec:bvp-differences |
| $\alpha$ | hệ số truyền nhiệt từ thanh ra không khí | @sec:bvp-differences |
| $\mu$ | nghịch đảo của quãng đường trên đó nhiệt độ của một thanh dài chỉ còn $1/e$ | @sec:bvp-differences |
| $h$ | bước của lưới | @sec:bvp-differences |
| $q$ | phần nhỏ $\mu^2h^2$ của đường chéo; trong @sec:bvp-eigen, các $q_i$ là các phần tử trụ | @sec:bvp-differences |
| $\lambda$ | một giá trị riêng của $-\mathrm{d}^2/\mathrm{d}x^2$ hoặc của ma trận của nó | @sec:bvp-eigen |
| $N$ | số điểm trong của lưới | @sec:bvp-eigen |
| $d_i$ | các phần tử đường chéo của một ma trận ba đường chéo | @sec:bvp-eigen |
| $e_i$ | các phần tử ngoài đường chéo của một ma trận ba đường chéo, $e_i$ nối hàng $i$ với hàng $i + 1$ | @sec:bvp-eigen |
| $c$ | $\hbar^2/2m$, tính bằng eV nm$^2$ | @sec:bvp-eigen |
