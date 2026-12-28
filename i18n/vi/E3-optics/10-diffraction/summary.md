---
title: Tóm tắt
source: content/E3-optics/10-diffraction/summary.md
source_hash: "c0adb808"
translator: agent
reviewed_by: ""
---

- Ánh sáng đi qua một mép hoặc một lỗ nhỏ thì loe vào vùng bóng. Sợi tóc dày \qty{70}{\micro m} trong chùm laser đỏ tạo ra một hàng đốm ngang bức tường, với các khoảng tối cách nhau \qty{18.6}{mm} ở \qty{2.0}{m}.
- Theo nguyên lí Huygens-Fresnel, mỗi mảnh của lỗ gửi một sóng con, và trường phía sau là tổng của chúng cùng với pha: $E_P = (i/\lambda)\int E_A K(\chi)e^{-ikr}/r\,\mathrm{d}A$. Hệ số nghiêng $K = (1 + \cos\chi)/2$ bằng 0 ở phía thẳng sau, nên không có sóng nào chạy ngược lại.
- Gần trục, $1/r$ hầu như không đổi trên khắp lỗ, nhưng phải giữ pha $kr$ cẩn thận. Khi $r$ thay đổi nửa bước sóng, sóng con quay ngược lại.
- Số Fresnel là $N_\mathrm{F} = b^2/(\lambda L)$, với $b$ là nửa độ rộng hoặc bán kính. Số này đếm số nửa bước sóng mà đường đi từ mép dài hơn đường đi từ giữa. Với $N_\mathrm{F} \ll 1$, ảnh là ảnh nhiễu xạ xa của nhiễu xạ Fraunhofer, giữ nguyên hình dạng khi lớn dần. Với $N_\mathrm{F} \gg 1$, ảnh là bóng sắc nét của các tia.
- Sợi tóc ở trong trường xa từ khoảng \qty{2}{mm} trở đi, còn khe rộng \qty{1}{mm} thì từ xa hơn nhiều so với \qty{0.4}{m}. Thấu kính cho thấy ảnh nhiễu xạ xa trên mặt phẳng tiêu, tại $X = f\theta$.
- Ảnh nhiễu xạ xa của khe rộng $a$ là $I = I_0(\sin\beta/\beta)^2$, với $\beta = \pi a\sin\theta/\lambda$. Đó là biến đổi Fourier của hàm hình hộp, và là định luật của M2 cho khe hở.
- Các phasor của các dải của khe tạo thành một cung có độ dài cố định $E_0$, quay một góc $2\beta$. Dây cung tương ứng là $E_0\sin\beta/\beta$. Chuỗi khép thành đường tròn ở các điểm không, $a\sin\theta = m\lambda$ với $m \ne 0$.
- Các vân sáng phụ đạt 4,7 và 1,6 phần trăm của tâm, tại $\tan\beta = \beta$. Vân sáng giữa chứa 90 phần trăm ánh sáng.
- Trên bức tường ở khoảng cách $L$, vân sáng giữa rộng $W = 2\lambda L/a$. Khe \qty{0.10}{mm} trong ánh sáng \qty{650}{nm} cho \qty{26.0}{mm} ở \qty{2.0}{m}. Khe hẹp đi một nửa thì vân rộng gấp đôi, còn tâm vân giảm còn một phần tư.
- Lỗ chữ nhật cho tích của hai ảnh nhiễu xạ khe, một lưới đốm. Cạnh hẹp của lỗ cho độ loe rộng.
- Lỗ tròn đường kính $D$ cho ảnh nhiễu xạ Airy $I = I_0[2J_1(u)/u]^2$, với $u = \pi D\sin\theta/\lambda$. Vân tối thứ nhất nằm ở $\sin\theta_1 = 1{,}22\lambda/D$. Các vòng đạt 1,75 và 0,42 phần trăm, và đĩa ở giữa chứa 84 phần trăm ánh sáng.
- Theo tiêu chuẩn Rayleigh, hai điểm vừa đủ phân biệt được khi tâm của ảnh này rơi vào vân tối thứ nhất của ảnh kia. Khi đó khoảng cách góc của chúng là $\theta_\mathrm{R} = 1{,}22\lambda/D$. Tổng khi đó lõm xuống còn 0,735 ở giữa hai điểm. Kính thiên văn Không gian Hubble đạt $0{,}058''$, và đồng tử \qty{5}{mm} phân biệt được hai đèn pha ở xa tới \qty{10}{km}.
- Cho ánh sáng đi ngược lại, vật kính của kính hiển vi hội tụ một hình nón có nửa góc ở đỉnh $\alpha$ lên mặt phẳng vật. Bán kính của vết sáng cho giới hạn $d_\mathrm{min} = 0{,}61\lambda/\mathrm{NA}$, với $\mathrm{NA} = n\sin\alpha$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda$ | bước sóng của ánh sáng | @sec:dif-huygens-fresnel |
| $k$ | số sóng, $2\pi/\lambda$ | @sec:dif-huygens-fresnel |
| $E_A$ | trường của ánh sáng trong lỗ | @sec:dif-huygens-fresnel |
| $E_P$ | trường tại điểm $P$ phía sau lỗ | @sec:dif-huygens-fresnel |
| $r$ | khoảng cách từ một điểm của lỗ tới $P$ | @sec:dif-huygens-fresnel |
| $\chi$ | góc giữa pháp tuyến của lỗ và đường thẳng tới $P$ | @sec:dif-huygens-fresnel |
| $K$ | hệ số nghiêng, $(1 + \cos\chi)/2$ | @sec:dif-huygens-fresnel |
| $L$ | khoảng cách từ lỗ tới màn | @sec:dif-huygens-fresnel |
| $b$ | nửa độ rộng của khe, hoặc bán kính của lỗ tròn | @sec:dif-huygens-fresnel |
| $N_\mathrm{F}$ | số Fresnel, $b^2/(\lambda L)$ | @sec:dif-huygens-fresnel |
| $x'$ | vị trí ngang qua khe, tính từ giữa khe | @sec:dif-huygens-fresnel |
| $X$ | khoảng cách tới trục trên màn | @sec:dif-huygens-fresnel |
| $f$ | tiêu cự của thấu kính | @sec:dif-huygens-fresnel |
| $a$ | độ rộng của khe | @sec:dif-slit |
| $\theta$ | góc của một điểm xa so với trục | @sec:dif-slit |
| $\beta$ | nửa độ lệch pha giữa hai mép khe, $\pi a\sin\theta/\lambda$ | @sec:dif-slit |
| $I_0$ | độ rọi năng lượng ở phía thẳng trước | @sec:dif-slit |
| $E_0$ | trường ở phía thẳng trước, độ dài của chuỗi phasor | @sec:dif-slit |
| $m$ | bậc của điểm không | @sec:dif-slit |
| $y$ | độ cao của một điểm trên tường, tính từ tâm | @sec:dif-slit |
| $W$ | độ rộng của vân sáng giữa | @sec:dif-slit |
| $a_x$ | độ rộng của lỗ chữ nhật | @sec:dif-slit |
| $a_y$ | chiều cao của lỗ chữ nhật | @sec:dif-slit |
| $\theta_x$ | góc của một điểm xa sang bên | @sec:dif-slit |
| $\theta_y$ | góc của một điểm xa lên trên | @sec:dif-slit |
| $\beta_x$ | $\pi a_x\sin\theta_x/\lambda$ | @sec:dif-slit |
| $\beta_y$ | $\pi a_y\sin\theta_y/\lambda$ | @sec:dif-slit |
| $D$ | đường kính của lỗ tròn | @sec:dif-circle |
| $u$ | $\pi D\sin\theta/\lambda$ | @sec:dif-circle |
| $J_1$ | hàm Bessel bậc một | @sec:dif-circle |
| $\theta_1$ | góc của vân tối thứ nhất | @sec:dif-circle |
| $\theta_\mathrm{R}$ | góc Rayleigh, $1{,}22\lambda/D$ | @sec:dif-circle |
| $\alpha$ | nửa góc ở đỉnh của hình nón ánh sáng mà vật kính thu vào | @sec:dif-circle |
| $n$ | chiết suất giữa vật và vật kính | @sec:dif-circle |
| $\mathrm{NA}$ | khẩu độ số, $n\sin\alpha$ | @sec:dif-circle |
| $d_\mathrm{min}$ | khoảng cách nhỏ nhất mà kính hiển vi phân biệt được | @sec:dif-circle |
