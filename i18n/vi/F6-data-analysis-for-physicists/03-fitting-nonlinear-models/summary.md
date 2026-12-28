---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/summary.md
source_hash: "0689cd80"
translator: agent:m1ch08
reviewed_by: ""
---

- Một mô hình tuyến tính theo các tham số khi nó là tổng của các tham số nhân với những hàm cố định của $x$. Thời gian tắt dần, độ rộng hay tâm của một đỉnh và một tần số đi vào mô hình theo cách khác, và khi đó hệ phương trình chuẩn của F2 không có công thức nghiệm.
- Mẹo cũ khớp một đường thẳng qua $(t, \ln y)$ làm méo sai số. Nó bỏ đi những số đọc bằng hay nhỏ hơn không và gán cho các điểm nhiễu trọng số quá lớn. Với sự tắt dần mô phỏng, nó lệch xuống thấp và tản mát gấp bốn lần phép khớp đường cong.
- Gauss-Newton thay mô hình bằng tiếp tuyến của nó và giải $\mathsf{J}^\mathsf{T}\mathsf{J}\,\delta = \mathsf{J}^\mathsf{T}\mathbf{r}$. Một đường thẳng tới đích sau một bước. Gần cực tiểu, phương pháp hội tụ nhanh; ở xa, bước có thể chạy mất.
- Levenberg-Marquardt cộng thêm $\lambda$ nhân đường chéo của $\mathsf{J}^\mathsf{T}\mathsf{J}$. Một bước làm $\chi^2$ tăng thì bị từ chối và $\lambda$ tăng mười lần; một bước làm nó giảm thì được nhận và $\lambda$ giảm mười lần. Với $\lambda$ lớn, bước ngắn và đi xuống dốc.
- Một phép khớp dừng khi các bước nhỏ hơn khoảng $10^{-8}$ của mỗi tham số, tức căn bậc hai của sai số làm tròn. Hội tụ chỉ có nghĩa là các bước đã trở nên nhỏ. Từ một điểm xuất phát kém, như điểm xuất phát thứ nhất của NIST cho Eckerle4, phép khớp có thể kết thúc ở một vạch gần như phẳng. Giá trị xuất phát đến từ vật lí và từ một cái nhìn vào dữ liệu.
- Ma trận độ bất định của các tham số khớp được là nghịch đảo của độ cong của $-\ln L$ tại cực tiểu, $\mathsf{V} \approx \mathsf{H}^{-1} \approx (\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$. Với một đường thẳng, nó đúng chính xác, và các bộ mô phỏng xác nhận nó cho sự tắt dần và đường cộng hưởng.
- Các tham số khớp được tương quan với nhau. Chiều cao và độ rộng của một đỉnh có $r = -0.71$, vì các số đọc xác định diện tích tốt nhất. Mọi kết quả dùng hai tham số đều cần đến hiệp phương sai.
- Khi các số đọc không có độ bất định cho sẵn, hãy nhân $\mathsf{V}$ với $\chi^2/(n - m)$. Làm vậy là giả định mô hình đúng. Khi độ bất định đã biết, đừng nhân. Phần dư của Eckerle4 chạy thành những đoạn dài cùng dấu, nên các độ bất định đã nhân của nó đo chỗ khớp sai của mô hình.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g(x; \theta)$ | mô hình, với các tham số $\theta$ | @sec:nlf-models |
| $r_i$ | phần dư chuẩn hoá $(y_i - g(x_i; \theta))/u_i$ | @sec:nlf-models |
| $f$ | tần số của nguồn kích thích | @sec:nlf-models |
| $f_0$ | tâm của một đường cộng hưởng | @sec:nlf-models |
| $H$ | chiều cao của một đường cộng hưởng | @sec:nlf-models |
| $\mathsf{J}$ | ma trận Jacobi, $J_{ij} = (1/u_i)\, \partial g(x_i; \theta)/\partial \theta_j$ | @sec:nlf-gauss-newton |
| $\delta$ | bước của các tham số | @sec:nlf-gauss-newton |
| $\lambda$ | hệ số hãm của phương pháp Levenberg-Marquardt | @sec:nlf-gauss-newton |
| $\mathsf{H}$ | ma trận các đạo hàm bậc hai của $-\ln L$ tại cực tiểu của nó | @sec:nlf-covariance |
| $\mathsf{V}$ | ma trận độ bất định của các tham số khớp được | @sec:nlf-covariance |
| $Q$ | hệ số phẩm chất $f_0/\Gamma$ | @sec:nlf-covariance |
