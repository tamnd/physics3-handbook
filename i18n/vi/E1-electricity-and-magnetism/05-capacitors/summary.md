---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/05-capacitors/summary.md
source_hash: "a6df1bd8"
translator: agent:e1ch02
reviewed_by: ""
---

- Vật dẫn ở trạng thái cân bằng. Khi không có điện tích nào chuyển động (@def:cap-equilibrium), điện trường bên trong kim loại bằng không, mọi điện tích thừa nằm trên bề mặt, và toàn bộ vật dẫn có cùng một điện thế. Ngay bên ngoài, điện trường vuông góc với bề mặt và có độ lớn $\sigma/\varepsilon_0$ (@eq:cap-surface-field).
- Mũi nhọn. Hai quả cầu nối với nhau bằng một dây dẫn có $\sigma_1/\sigma_2 = R_2/R_1$ và $E = V/R$ tại mỗi bề mặt (@eq:cap-two-spheres). Điện tích dày đặc nhất và điện trường mạnh nhất ở chỗ bề mặt nhọn nhất. Một quả cầu \qty{10}{cm} trong không khí giữ được nhiều nhất khoảng \qty{3e5}{V}, và một mũi nhọn \qty{1}{mm} chỉ vài kilôvôn. Cột thu lôi dùng điều này: không khí ở đầu của nó bị đánh thủng trước.
- Chỉ có một nghiệm. Khi biết các điện tích và điện thế hoặc điện tích của mỗi vật dẫn, chỉ có một điện trường thỏa mãn các điều kiện. Một phỏng đoán thỏa mãn chúng chính là đáp số.
- Ảnh điện. Một điện tích $q$ ở độ cao $a$ phía trên một mặt phẳng nối đất, ở phía trên mặt phẳng, có điện trường của $q$ và một ảnh $-q$ ở độ sâu $a$ (@eq:cap-image). Mật độ điện tích hưởng ứng lớn nhất ở ngay dưới điện tích, và tổng điện tích hưởng ứng bằng $-q$ (@eq:cap-induced). Mặt phẳng kéo điện tích với lực $kq^2/(2a)^2$ (@eq:cap-image-force). Với một electron cách một kim loại \qty{1}{nm}, công thắng lực này là \qty{0.36}{eV}.
- Điện dung. Hai vật dẫn mang $+Q$ và $-Q$ với hiệu điện thế $V$ có điện dung $C = Q/V$, đo bằng fara (@def:cap-capacitance). Nó chỉ phụ thuộc vào hình dạng, kích thước và vị trí của các vật dẫn, và vào chất cách điện giữa chúng. Hai bản phẳng: $\varepsilon_0 A/d$ (@eq:cap-plates). Một quả cầu đứng riêng: $4\pi\varepsilon_0 R$ (@eq:cap-sphere), \qty{710}{µF} đối với Trái Đất. Một cáp đồng trục: $2\pi\varepsilon_0/\ln(b/a)$ cho mỗi mét (@eq:cap-coax), \qty{47}{pF/m} đối với một cáp mảnh có không khí bên trong.
- Mép. Điện trường phình ra ở mép của các bản thật, và điện dung lớn hơn $\varepsilon_0 A/d$: lớn hơn 17 % với các dải rộng $10d$ và 2 % với $100d$.
- Ghép tụ điện. Khi ghép song song, mỗi tụ điện có cùng hiệu điện thế và $C_\text{eq} = C_1 + C_2 + \cdots$ (@eq:cap-parallel). Khi ghép nối tiếp, mỗi tụ có cùng điện tích và $1/C_\text{eq} = 1/C_1 + 1/C_2 + \cdots$ (@eq:cap-series); tụ điện nhỏ nhất nhận hiệu điện thế lớn nhất.
- Năng lượng. Một tụ điện được nạp đến điện tích $Q$ ở hiệu điện thế $V$ chứa $U = Q^2/(2C) = \tfrac12 CV^2 = \tfrac12 QV$ (@eq:cap-energy). Nguồn điện cung cấp $QV$; nửa còn lại làm nóng dây dẫn.
- Năng lượng trong điện trường. Giữa hai bản $U = \tfrac12\varepsilon_0E^2 \times Ad$ (@eq:cap-energy-plates): mật độ năng lượng $u_E = \tfrac12\varepsilon_0E^2$ nhân với thể tích. Lấy tích phân cùng mật độ này trong cáp đồng trục, ta lại được $Q^2/(2C)$.
- Lực. Mỗi bản kéo bản kia với lực $F = Q^2/(2\varepsilon_0A) = \tfrac12 QE$ (@eq:cap-force), vì mỗi bản chỉ chịu điện trường của bản kia. Mỗi bề mặt kim loại tích điện chịu một áp suất hướng ra ngoài $\sigma^2/(2\varepsilon_0) = u_E$ (@eq:cap-pressure).
- Điện môi. Một chất cách điện lấp đầy khe hở nhân điện dung với hằng số điện môi $\kappa$ của nó (@eq:cap-kappa). Phân tử không phân cực bị kéo giãn trong điện trường, phân tử phân cực còn quay theo. Các chất lỏng không phân cực có $\kappa$ gần 2, nước có 78,5 ở 25 °C.
- Phân cực. Mômen lưỡng cực trên mỗi đơn vị thể tích $\mathbf{P}$ để lại điện tích liên kết $\sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}}$ trên các mặt (@eq:cap-bound). Trong một điện môi đơn giản $\mathbf{P} = \varepsilon_0\chi_e\mathbf{E}$. Một điện môi lấp đầy khe hở của một tụ điện có điện tích không đổi làm điện trường giảm xuống $E_0/\kappa$, với $\kappa = 1 + \chi_e$ (@eq:cap-slab-field). Các lớp điện môi tác dụng như các tụ điện ghép nối tiếp (@eq:cap-layers).
- Cảm ứng điện. Thông lượng của $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ (@eq:cap-displacement) chỉ do điện tích tự do quyết định (@eq:cap-gauss-d). Mật độ năng lượng trong một điện môi là $\tfrac12\kappa\varepsilon_0E^2$.
- Đánh thủng. Khi điện trường vượt quá độ bền điện, chất cách điện dẫn điện. Không khí, ở khoảng \qty{3e6}{V/m}, tự phục hồi; chất rắn giữ lại chỗ hỏng, nên mỗi tụ điện có một hiệu điện thế định mức.
- Bài thí nghiệm. Các bản bằng giấy nhôm với các miếng giấy đệm cho $C$ theo $A/d$ trên một đường thẳng. Hệ số góc là $\varepsilon_0 = \qty{8.9(4)e-12}{F/m}$, và tung độ gốc là điện dung kí sinh khoảng \qty{20}{pF}. Giấy có $\kappa = 2{,}7$.
