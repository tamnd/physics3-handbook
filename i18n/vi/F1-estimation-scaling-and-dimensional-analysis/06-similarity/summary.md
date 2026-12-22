---
title: "Tóm tắt"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/summary.md
source_hash: "ffd39155"
translator: agent:f1
reviewed_by: ""
---

- Một mô hình và vật của nó có thể có ba loại đồng dạng: hình học, cùng hình dạng; động học, cùng kiểu dòng chảy; động lực học, cùng tỉ số của các lực. Định luật đồng dạng có hai điều kiện: danh sách của định luật đầy đủ, và mô hình có cùng hình dạng và cùng giá trị của mọi nhóm độc lập. Khi đó mô hình có cùng giá trị của nhóm chứa đại lượng chưa biết. Khi đó các lực có tỉ số $\rho v^{2} L^{2}$. Hai quạt cùng một hình dạng tuân theo định luật này: một quạt lớn gấp đôi quay với 0,75 tốc độ đẩy lượng không khí gấp 6 lần với công suất gấp 13,5 lần.
- Số Reynolds $\mathrm{Re} = vL/\nu$ là bậc độ lớn của tỉ số giữa quán tính và độ nhớt. Độ nhớt thắng khi $\mathrm{Re} \ll 1$. Vệt sau một hình trụ dài ổn định dưới $\mathrm{Re} = 49$ và tạo ra một dãy xoáy ở trên giá trị đó. Các vật chuyển động trải dài 14 bậc lũy thừa của 10 của $\mathrm{Re}$. Một vi khuẩn tắt động cơ của nó trôi được $\qty{6.6e-12}{m}$. Một mô hình máy bay với $\lambda = 5$ cần tốc độ gấp 5 lần trong cùng không khí, và khi đó số Mach làm thay đổi dòng chảy.
- Số Froude $\mathrm{Fr} = v^{2}/(gL)$ là bậc độ lớn của tỉ số giữa quán tính và trọng lực, với các dòng chảy có mặt thoáng. Một con tàu gặp sóng mũi của chính nó ở tốc độ thân tàu, $\mathrm{Fr} = 1/(2\pi)$: 21,6 m/s với 300 m. Đi bộ là một con lắc lộn ngược và cần $\mathrm{Fr} \le 1$. Người ta chuyển sang chạy ở gần $\mathrm{Fr} = 0.5$ xuống đến 0,4 trọng trường của Trái Đất. Trong trọng trường của Mặt Trăng, họ chuyển ở tốc độ gấp 1,67 lần tốc độ mà quy tắc dự đoán.
- Lực cản của một con tàu tuân theo $C_\mathrm{T} = f(\mathrm{Re}, \mathrm{Fr})$. Một mô hình với $\lambda = 50$ cần 1,70 m/s để có cùng $\mathrm{Fr}$ nhưng cần 506 m/s để có cùng $\mathrm{Re}$, nên không mô hình nào trong nước có cả hai. Phương pháp Froude chia $C_\mathrm{T}$ thành một phần ma sát lấy từ đường ITTC 1957 và một phần dư mà mô hình cho. Với tàu container nó cho 2,20 MN và 26,4 MW, trong khi việc chia tỉ lệ toàn bộ lực cản theo $\lambda^{3}$ cho giá trị lớn hơn 1,69 lần. Số Mach và số Weber cùng với $\mathrm{Re}$ và $\mathrm{Fr}$ dùng cho các dòng khí nhanh và cho sức căng bề mặt.
- Mô hình chèo thuyền của McMahon, với công suất và khối lượng tỉ lệ với $n$, cho $v \propto n^{1/9}$. Các thành tích tốt nhất thế giới cho $0.102 \pm 0.006$ với nam và $0.098 \pm 0.010$ với nữ, trong phạm vi hai độ bất định chuẩn của $0.111$.
- Trong bài thực hành, các chồng cốc giấy rơi với $v_\text{t} \propto \sqrt{n}$ khi $C_\mathrm{D}$ không đổi. Các số đọc mô phỏng cho độ dốc $0.484 \pm 0.007$, thấp vì chồng 9 cốc chưa đạt tốc độ giới hạn của nó. Ba chồng nhẹ cho $0.499 \pm 0.002$.
- Sáu ý là sai. Đúng hình dạng là chưa đủ, và một mô hình hiếm khi chuyển động ở tốc độ của vật. Một mô hình không cần khớp mọi nhóm, và $\mathrm{Re}$ không chỉ nói về kích thước. Quy tắc đi bộ và chạy không đúng ở trọng trường thấp, và một phép khớp lệch khỏi định luật trước hết đòi hỏi kiểm tra các điều kiện.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda$ | hệ số tỉ lệ, độ dài của vật chia cho độ dài của mô hình | @sec:smy-similarity |
| $L_\text{m}$ | độ dài của một mô hình | @sec:smy-similarity |
| $v_\text{m}$ | tốc độ của một mô hình | @sec:smy-similarity |
| $F_\text{m}$ | lực lên một mô hình | @sec:smy-similarity |
| $P$ | công suất | @sec:smy-similarity |
| $\mathrm{Re}$ | số Reynolds, $\rho v L/\eta$ | @sec:smy-reynolds |
| $\nu$ | độ nhớt động học, $\eta/\rho$ | @sec:smy-reynolds |
| $\mathrm{Ma}$ | số Mach, $v/c$ | @sec:smy-reynolds |
| $\mathrm{Fr}$ | số Froude, $v^{2}/(gL)$ | @sec:smy-froude |
| $v_\text{hull}$ | tốc độ thân tàu của một con tàu | @sec:smy-froude |
| $C_\mathrm{T}$ | hệ số lực cản toàn phần của một thân tàu, tính với diện tích ướt | @sec:smy-model-tests |
| $S$ | diện tích ướt của một thân tàu | @sec:smy-model-tests |
| $C_\mathrm{F}$ | phần ma sát của $C_\mathrm{T}$ | @sec:smy-model-tests |
| $C_\mathrm{R}$ | phần dư của $C_\mathrm{T}$ | @sec:smy-model-tests |
| $\mathrm{We}$ | số Weber, $\rho v^{2} L/\gamma_\mathrm{s}$ | @sec:smy-model-tests |
| $n$ | số người chèo, hoặc số cốc giấy trong một chồng | @sec:smy-rowing |
| $v_\text{t}$ | tốc độ giới hạn | @sec:smy-cases-lab |
| $W$ | trọng lượng của một chồng cốc | @sec:smy-cases-lab |
