---
title: Lời giải
source: content/A1-astronomy/05-spectra/solutions.md
source_hash: "4d3cd6ea"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spc-prism-grating
1. Lăng kính làm lệch ánh sáng tím nhiều nhất. Cách tử gửi ánh sáng đỏ ra xa chùm tia đi thẳng nhất, vì ở mỗi bậc góc tăng theo bước sóng.
2. Chu kì là $d = (1/300)\,\mathrm{mm} = \qty{3333}{nm}$, nên $\sin\theta = \qty{500}{nm}/\qty{3333}{nm} = 0{,}1500$ và $\theta = \qty{8.63}{°}$.
3. Góc như nhau ở chỗ $m\lambda$ như nhau: $3\lambda = 2 \times \qty{650}{nm} = \qty{1300}{nm}$, nên $\lambda = \qty{433.3}{nm}$, màu tím.
4. Cặp vạch cần $R = 274{,}5$. Ở bậc hai $R = 2N$, nên $N = 137{,}25$, và phải chiếu sáng ít nhất 138 vạch.
5. Khe cho ánh sáng của một ngôi sao đi qua và chặn ánh sáng của các sao bên cạnh, mà quang phổ của chúng sẽ rơi chồng lên quang phổ của nó. Mỗi bước sóng tạo một ảnh của khe, nên khe hẹp còn cho các vạch sắc nét.
:::

::: answer chk:spc-blackbody
1. Vật phát sáng trắng vàng.
2. $T = \const{b}/\qty{1.0e-6}{m} = \qty{2.9e3}{K}$.
3. Công suất từ mỗi mét vuông tăng $2^4 = 16$ lần, và bước sóng của đỉnh giảm một nửa.
4. Không. Đỉnh của Rigel nằm gần $\qty{240}{nm}$, trong vùng tử ngoại, mà không khí hấp thụ. Chỉ một kính thiên văn ở trên lớp không khí mới đo được nó.
5. Điểm cao nhất của phổ đo được nằm ở chỗ các vạch tối và các lớp của Mặt Trời làm thay đổi đường cong nhiều nhất; định luật Wien biến nó thành $\qty{6432}{K}$, xa giá trị đúng. Tổng công suất là một tổng trên mọi bước sóng, và nhiệt độ hiệu dụng được định nghĩa từ nó.
:::

## Bài tập

::: answer exr:spc-newton-band
(a) Khoảng $\qty{31}{′}$, gần với góc trông của Mặt Trời. (b) $\qty{2.31}{°}$. (c) Khoảng 5.
:::

::: solution exr:spc-newton-band
(a) Mỗi điểm của lỗ gửi đi một nón ánh sáng rộng bằng góc $\alpha$ của Mặt Trời. Trên bức tường, cách 264 inch, ảnh của một màu là cái lỗ được mở rộng thêm $264\alpha$: $2{,}625 = 0{,}25 + 264\alpha$, với mọi độ dài tính bằng inch. Vậy $\alpha = 2{,}375/264 = \qty{0.008996}{rad}$. Tính bằng phút cung, góc này là $0{,}008996 \times (180/\pi) \times 60 = \qty{30.9}{′}$, khoảng $\qty{31}{′}$. Trong một năm, Mặt Trời trải từ $\qty{31.4}{′}$ đến $\qty{32.5}{′}$, hơn nửa độ một chút, nên bề rộng của dải là bề rộng ảnh của Mặt Trời và không gì hơn. (b) Ảnh tròn của ánh sáng tím có tâm cách một đầu nửa bề rộng, và ảnh của ánh sáng đỏ có tâm cách đầu kia nửa bề rộng. Hai tâm cách nhau $13{,}25 - 2{,}625 = 10{,}625$ inch. Nhìn từ lăng kính, khoảng này là $10{,}625/264 = \qty{0.04025}{rad}$, hay $\qty{2.31}{°}$. (c) $13{,}25/2{,}625 = 5{,}05$, đúng là "lớn hơn khoảng năm lần" của Newton.
:::

::: answer exr:spc-grating-angles
(a) $\qty{404.5}{nm}$, $\qty{435.9}{nm}$, $\qty{546.2}{nm}$, $\qty{809.3}{nm}$, $\qty{871.7}{nm}$ và $\qty{1092.2}{nm}$. (b) Chia đôi, ba giá trị cuối cho $\qty{404.7}{nm}$, $\qty{435.9}{nm}$ và $\qty{546.1}{nm}$. (c) Thủy ngân.
:::

::: solution exr:spc-grating-angles
(a) Chu kì là $d = (1/500)\,\mathrm{mm} = \qty{2000}{nm}$. Với $m = 1$, @eq:spc-grating cho $\lambda = d\sin\theta$. Với $\qty{11.67}{°}$, $\lambda = \qty{2000}{nm} \times 0{,}20225 = \qty{404.5}{nm}$. Cùng phép tính đó cho $\qty{435.9}{nm}$ với $\qty{12.59}{°}$, $\qty{546.2}{nm}$ với $\qty{15.85}{°}$, $\qty{809.3}{nm}$ với $\qty{23.87}{°}$, $\qty{871.7}{nm}$ với $\qty{25.84}{°}$ và $\qty{1092.2}{nm}$ với $\qty{33.10}{°}$. (b) Ba giá trị cuối vượt quá $\qty{700}{nm}$, nên mắt không thể thấy chúng ở bậc một. Ở bậc hai $\lambda = d\sin\theta/2$, cho $\qty{404.7}{nm}$, $\qty{435.9}{nm}$ và $\qty{546.1}{nm}$. Các giá trị này khớp với ba vạch đầu trong khoảng $\qty{0.2}{nm}$, và chúng có cùng màu. (c) Các vạch ở $\qty{405}{nm}$, $\qty{436}{nm}$ và $\qty{546}{nm}$ là các vạch tím, lam và lục mạnh của thủy ngân trong @fig:spc-element-strips. NIST cho $\qty{404.66}{nm}$, $\qty{435.83}{nm}$ và $\qty{546.07}{nm}$ trong không khí [@kramida2026].
:::

::: answer exr:spc-echelle
(a) Bậc 43, ở $\qty{63.09}{°}$. (b) $R = 135\,880$, và $\Delta\lambda = \qty{0.00483}{nm}$. (c) $\qty{2.21}{km/s}$. (d) $\qty{641.36}{nm}$ ở bậc 44 và $\qty{671.90}{nm}$ ở bậc 42. Các bậc chồng lên nhau, và cần một bộ phận thứ hai để tách chúng ra.
:::

::: hint exr:spc-echelle
(a) Chu kì là $d = (1/31{,}6)\,\mathrm{mm} = \qty{31646}{nm}$. Tính $d\sin\qty{63}{°}/\lambda$, gần với một số nguyên, làm tròn nó, rồi tìm $\theta$ từ @eq:spc-grating. (b) $100 \times 31{,}6 = 3160$ vạch được chiếu sáng; dùng @eq:spc-resolving-power. (c) Tốc độ là $c/R$. (d) Ở một góc, $m\lambda$ như nhau ở mọi bậc, nên bậc 44 gửi $43/44$ của $\qty{656.279}{nm}$ tới đó. Các bậc cách nhau bao xa, và một đầu thu ở một điểm nhận được gì?
:::

::: solution exr:spc-echelle
(a) Chu kì là $d = (1/31{,}6)\,\mathrm{mm} = \qty{31646}{nm}$. Gần $\qty{63}{°}$, @eq:spc-grating cho $m = d\sin\theta/\lambda = \qty{31646}{nm} \times 0{,}8910/\qty{656.279}{nm} = 42{,}96$. Bậc phải là một số nguyên, nên nó là 43, và $\sin\theta = 43 \times \qty{656.279}{nm}/\qty{31646}{nm} = 0{,}8917$, $\theta = \qty{63.09}{°}$. (b) Chùm sáng chiếu sáng $N = 100 \times 31{,}6 = 3160$ vạch. Theo @eq:spc-resolving-power, $R = mN = 43 \times 3160 = 135\,880$, và $\Delta\lambda = \lambda/R = \qty{656.279}{nm}/135\,880 = \qty{0.00483}{nm}$. Một cách tử 600 vạch trên milimét ở bậc một, với cùng $\qty{100}{mm}$ được chiếu sáng, chỉ cho $R = 60\,000$. (c) $v = c\,\Delta\lambda/\lambda = c/R = \qty{299792}{km/s}/135\,880 = \qty{2.21}{km/s}$. (d) Ở một góc, $m\lambda$ như nhau: $43 \times \qty{656.279}{nm} = \qty{28220.0}{nm}$. Bậc 44 gửi $\qty{28220.0}{nm}/44 = \qty{641.36}{nm}$ tới cùng góc đó, và bậc 42 gửi $\qty{28220.0}{nm}/42 = \qty{671.90}{nm}$. Các bậc chỉ cách nhau khoảng $\qty{15}{nm}$, nên ánh sáng của nhiều bước sóng rơi vào mỗi điểm. Một lăng kính hay một cách tử thô đặt vuông góc dời mỗi bậc sang ngang một lượng khác nhau, và đầu thu giữ quang phổ thành một chồng các hàng ngắn, mỗi hàng cho một bậc.
:::

::: answer exr:spc-three-curves
(a) A gần $\qty{320}{nm}$, B gần $\qty{480}{nm}$, C gần $\qty{720}{nm}$. (b) $\qty{9.1e3}{K}$, $\qty{6.0e3}{K}$ và $\qty{4.0e3}{K}$. (c) C ngả đỏ, B trắng, A ngả xanh. (d) A, khoảng 27 lần nhiều hơn; hình đã co giãn không cho thấy điều đó.
:::

::: solution exr:spc-three-curves
(a) Đỉnh của các đường cong nằm gần các đường lưới: A ở $\qty{320}{nm}$, B ở $\qty{480}{nm}$ và C ở $\qty{720}{nm}$, mỗi giá trị sai khoảng $\qty{10}{nm}$. (b) Theo @eq:spc-wien, $T = b/\lambda_\mathrm{max}$. Với A, $T = \const{b}/\qty{320e-9}{m} = \qty{9.1e3}{K}$. Với B, $\const{b}/\qty{480e-9}{m} = \qty{6.0e3}{K}$, và với C, $\const{b}/\qty{720e-9}{m} = \qty{4.0e3}{K}$. (c) Đường cong của C đi lên qua vùng nhìn thấy, nên màu đỏ trội hơn và C trông ngả đỏ, hay màu cam. Đường cong của B gần như phẳng qua vùng này, nên B trông trắng. Đường cong của A đi xuống qua vùng này, nên A trông ngả xanh. (d) Theo @eq:spc-stefan, công suất của một mét vuông tăng theo $T^4$. A, vật nóng nhất, phát ra gấp $(9{,}1/4{,}0)^4 = 27$ lần C. Hình không thể cho thấy điều này, vì mỗi đường cong được co giãn về cùng một chiều cao; chỉ còn lại hình dạng và vị trí của đỉnh.
:::

::: answer exr:spc-giant
(a) Có; cả hai đều có đỉnh ở $\qty{502}{nm}$. (b) Như nhau, $\qty{6.294e7}{W}$ cho mỗi mét vuông. (c) 100 lần. (d) $\qty{1.83e4}{K}$, với đỉnh gần $\qty{158}{nm}$, trong vùng tử ngoại.
:::

::: solution exr:spc-giant
(a) Với một vật đen, hình dạng của phổ chỉ phụ thuộc vào nhiệt độ, không phụ thuộc vào kích thước. Hai ngôi sao có cùng nhiệt độ, nên chúng có cùng màu, và theo @eq:spc-wien cả hai đều có đỉnh ở $\const{b}/\qty{5772}{K} = \qty{502}{nm}$. (b) Theo @eq:spc-stefan, công suất của một mét vuông chỉ phụ thuộc vào $T$, nên nó như nhau: $\qty{6.294e7}{W/m^2}$, như ở @ex:spc-sun-power. (c) Độ trưng là công suất của một mét vuông nhân với diện tích bề mặt, mà diện tích tăng theo bình phương của bán kính. Diện tích của ngôi sao khổng lồ lớn gấp $10^2 = 100$ lần, nên nó sáng gấp 100 lần Mặt Trời. (d) Với cùng diện tích như Mặt Trời và độ trưng gấp 100 lần, mỗi mét vuông phải phát ra gấp 100 lần, nên $T^4$ lớn gấp 100 lần. Khi đó $T = \qty{5772}{K} \times 100^{1/4} = \qty{5772}{K} \times 3{,}162 = \qty{1.83e4}{K}$. Đỉnh của nó ở $\const{b}/\qty{1.83e4}{K} = \qty{158}{nm}$, trong vùng tử ngoại.
:::

::: answer exr:spc-sun-from-flux
(a) $M = \qty{6.293e7}{W/m^2}$. (b) $\qty{5772}{K}$. (c) Khoảng $\qty{1.4}{K}$.
:::

::: solution exr:spc-sun-from-flux
(a) Không có công suất nào mất đi trên đường đi, nên độ trưng $L$ đi qua cả hai mặt cầu: $L = 4\pi R_\odot^2 M = 4\pi\,\mathrm{au}^2 F$. Do đó $M = F\,(\mathrm{au}/R_\odot)^2$. Tỉ số là $\const{au}/\const{R_sun} = 215{,}03$, bình phương của nó khoảng $4{,}624 \times 10^4$, và $M = \qty{1361}{W/m^2} \times 4{,}624 \times 10^4 = \qty{6.293e7}{W/m^2}$. (b) Theo @eq:spc-stefan, $T = (M/\sigma)^{1/4} = (\qty{6.293e7}{W/m^2}/\const{sigma})^{1/4} = \qty{5772}{K}$. (c) $T$ tăng theo $F^{1/4}$. Một thay đổi nhỏ của $F$ một phần 0,001 làm $T$ thay đổi một phần tư phần đó, 0,00025. Tức là $0{,}00025 \times \qty{5772}{K} = \qty{1.4}{K}$.
:::

::: answer exr:spc-stefan-program
(a) Tổng là $\qty{6.294e7}{W/m^2}$, bằng $\sigma T^4$ với sai khác nhỏ hơn một phần $10^5$. (b) 37 phần trăm. (c) 6 phần trăm. (d) Xem gợi ý.
:::

::: hint exr:spc-stefan-program
Trong Python, tính $\pi B_\lambda$ ở $\lambda = (i + 0{,}5)\,\qty{1}{nm}$ theo mét, nhân với bề rộng $\qty{1e-9}{m}$ và cộng theo $i$. So sánh các tổng với các dải rộng $\qty{1}{nm}$ và $\qty{10}{nm}$: nếu chúng khớp nhau thì bước đã đủ nhỏ. Phần đường cong quá $\qty{100}{\mu m}$ và dưới $\qty{10}{nm}$ hầu như không thêm gì ở $\qty{5772}{K}$. (d) So sánh vị trí đỉnh của mỗi đường cong, theo @eq:spc-wien, với vùng nhìn thấy.
:::

::: solution exr:spc-stefan-program
(a) Với các dải rộng $\qty{1}{nm}$, tổng là $\qty{6.294e7}{W/m^2}$, và $\sigma T^4 = \const{sigma} \times (\qty{5772}{K})^4 = \qty{6.294e7}{W/m^2}$. Hai giá trị khớp nhau với sai khác nhỏ hơn một phần $10^5$. Các phần của đường cong quá $\qty{100}{\mu m}$ và dưới $\qty{10}{nm}$ thêm ít hơn một phần $10^6$ ở nhiệt độ này. (b) Các dải từ $\qty{400}{nm}$ đến $\qty{700}{nm}$ cộng lại được 0,366 của tổng, khoảng 37 phần trăm. (c) Ở $\qty{2800}{K}$, cùng các dải đó cho 0,060 của tổng, khoảng 6 phần trăm. (d) Đỉnh của một dây tóc ở $\qty{2800}{K}$ nằm ở $\const{b}/\qty{2800}{K} = \qty{1.03}{\mu m}$, trong vùng hồng ngoại. Phần lớn công suất của nó đi ra dưới dạng ánh sáng hồng ngoại mà mắt không thấy được, và chỉ khoảng 6 phần trăm là ánh sáng nhìn thấy. Mặt Trời đặt đỉnh của nó trong vùng nhìn thấy và gửi tới đó một phần lớn gấp sáu lần. Một dây tóc nóng hơn sẽ tốt hơn, nhưng nó sẽ chảy hoặc hỏng nhanh hơn.
:::
