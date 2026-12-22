---
title: Lời giải
source: content/A1-astronomy/05-spectra/solutions.md
source_hash: "42d9e52b"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spc-ready
1. $f = c/\lambda = \const[4]{c}/(\qty{656e-9}{m}) = \qty{4.57e14}{Hz}$.
2. Nguồn đi ra xa, nên $v_\mathrm{src} = -v/20$ trong @eq:wsp-doppler, và $f' = \qty{1000}{Hz}/(1 + 1/20) = \qty{952}{Hz}$.
3. $\qty{30}{km/s}/\const[4]{c} = 1{,}0 \times 10^{-4}$. Mọi bước sóng tăng thêm một phần mười nghìn, quá nhỏ để mắt thấy được. Ánh sáng ra khỏi vùng đỏ ở một đầu được thay bằng ánh sáng hồng ngoại đi vào.
4. Trong một năm $\qty{365.26}{d}$, Trái Đất đi được $2\pi \times \qty{1}{au}$, nên tốc độ của nó là $\qty{29.8}{km/s}$.
5. Dọc theo đường đó, $\qty{50}{km/s} \times \cos\qty{60}{°} = \qty{25}{km/s}$. Vuông góc với nó, $\qty{50}{km/s} \times \sin\qty{60}{°} = \qty{43}{km/s}$.
:::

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

::: answer chk:spc-lines
1. Ống neon cho một quang phổ phát xạ, gồm các vạch sáng trên nền tối, phần lớn là vạch đỏ. Dây tóc nóng là một vật nóng và đặc, và cho một quang phổ liên tục.
2. Ở bước sóng của các vạch sáng của natri, tức cặp vạch vàng ở $\qty{589.0}{nm}$ và $\qty{589.6}{nm}$.
3. $\lambda = \qty{364.56}{nm} \times 25/21 = \qty{434.00}{nm}$, vạch H$\gamma$. NIST cho $\qty{434.047}{nm}$ trong không khí.
4. $E_4 = -\qty{13.6}{eV}/16 = \qty{-0.850}{eV}$. Photon mang $\qty{-0.850}{eV} - (\qty{-3.40}{eV}) = \qty{2.55}{eV}$, nên $\lambda = \qty{1239.84}{eV nm}/\qty{2.55}{eV} = \qty{486}{nm}$. Đó là H$\beta$.
5. Photon lam. Năng lượng tỉ lệ với $1/\lambda$, nên nó mang năng lượng gấp $650/450 = 1{,}44$ lần photon đỏ.
:::

::: answer chk:spc-sun-lines
1. C và F là hiđrô, H$\alpha$ và H$\beta$. D là natri.
2. Dải B do oxi trong không khí của Trái Đất gây ra, lớp không khí mà ánh sáng Mặt Trời đi qua trước khi tới một kính quang phổ trên mặt đất. Mọi ngôi sao nhìn từ mặt đất đều cho thấy dải này.
3. Trong chân không, vạch ở $1{,}000277 \times \qty{587.562}{nm} = \qty{587.725}{nm}$, nên $E = \qty{1239.84}{eV nm}/\qty{587.725}{nm} = \qty{2.11}{eV}$, hơi lớn hơn D2, vì bước sóng của nó hơi ngắn hơn.
4. Năm 1868, vạch vàng D3 của nó không khớp với nguyên tố nào đã biết trên Trái Đất, nên nguyên tố được đặt tên theo Mặt Trời, nơi người ta thấy vạch của nó. Mãi đến năm 1895 Ramsay mới tìm thấy cùng vạch đó trong một chất khí lấy từ một khoáng vật.
5. $Z = 0{,}0139$, tức 1,4 phần trăm. Oxi có phần lớn nhất, 0,6 phần trăm khối lượng của Mặt Trời, khoảng 40 phần trăm của $Z$.
:::

::: answer chk:spc-doppler
1. Vạch dời về phía bước sóng ngắn hơn, nên nguồn lại gần. $v_\mathrm{r} = \const[4]{c} \times (\qty{-0.12}{nm})/(\qty{500.00}{nm}) = \qty{-72}{km/s}$.
2. Ở $z = 0{,}5$, tốc độ gần bằng nửa tốc độ ánh sáng, không nhỏ so với $c$. Công thức chỉ giữ số hạng đầu theo $v/c$, và các số hạng nó bỏ đi không còn nhỏ nữa.
3. H$\beta$ dịch đi $0{,}01 \times \qty{486.14}{nm} = \qty{4.86}{nm}$, và H$\alpha$ dịch đi $\qty{6.56}{nm}$. Độ dịch tăng theo bước sóng; dịch chuyển đỏ như nhau cho cả hai.
4. Không dịch chút nào. Chỉ thành phần vận tốc dọc theo đường ngắm làm dịch các vạch, và ở đây nó bằng không.
5. Một chuyển động dọc theo đường đến Mặt Trời làm các vạch của cả hai mép dịch đi cùng một lượng. Hiệu của hai độ dịch không chứa nó.
:::

::: answer chk:spc-lab
1. Ở đây ánh sáng của khe tới đĩa DVD dưới góc $\alpha = \qty{45}{°}$, nên theo @eq:spc-lab-oblique bậc một của $\qty{523.3}{nm}$ đi ra dọc theo pháp tuyến, và vạch lục ở $\qty{546.1}{nm}$ đi ra ở $\qty{1.8}{°}$. Ở Q1 ánh sáng chiếu vuông góc vào đĩa DVD, và vạch lục đi ra ở $\qty{47.6}{°}$.
2. $\lambda = \qty{508.519}{nm} + \qty{0.24410}{nm} \times (2400 - 1938{,}8) = \qty{621.10}{nm}$, và $\sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (461{,}2 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.179}{nm^2}$, nên $\lambda = \qty{621.10}{nm} \pm \qty{0.42}{nm}$.
3. Không. Chúng nằm cách nhau $0{,}4/0{,}244 = 1{,}6$ điểm ảnh, ít hơn độ rộng của một vạch, khoảng 4 điểm ảnh, nên chúng nhập thành một.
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
(a) Chu kì là $d = (1/31{,}6)\,\mathrm{mm} = \qty{31646}{nm}$. Gần $\qty{63}{°}$, @eq:spc-grating cho $m = d\sin\theta/\lambda = \qty{31646}{nm} \times 0{,}8910/\qty{656.279}{nm} = 42{,}96$. Bậc phải là một số nguyên, nên nó là 43, và $\sin\theta = 43 \times \qty{656.279}{nm}/\qty{31646}{nm} = 0{,}8917$, $\theta = \qty{63.09}{°}$. (b) Chùm sáng chiếu sáng $N = 100 \times 31{,}6 = 3160$ vạch. Theo @eq:spc-resolving-power, $R = mN = 43 \times 3160 = 135\,880$, và $\Delta\lambda = \lambda/R = \qty{656.279}{nm}/135\,880 = \qty{0.00483}{nm}$. Một cách tử 600 vạch trên milimét ở bậc một, với cùng $\qty{100}{mm}$ được chiếu sáng, chỉ cho $R = 60\,000$. (c) $v = c\,\Delta\lambda/\lambda = c/R = \const{c}/135\,880 = \qty{2.21}{km/s}$. (d) Ở một góc, $m\lambda$ như nhau: $43 \times \qty{656.279}{nm} = \qty{28220.0}{nm}$. Bậc 44 gửi $\qty{28220.0}{nm}/44 = \qty{641.36}{nm}$ tới cùng góc đó, và bậc 42 gửi $\qty{28220.0}{nm}/42 = \qty{671.90}{nm}$. Các bậc chỉ cách nhau khoảng $\qty{15}{nm}$, nên ánh sáng của nhiều bước sóng rơi vào mỗi điểm. Một lăng kính hay một cách tử thô đặt vuông góc dời mỗi bậc sang ngang một lượng khác nhau, và đầu thu giữ quang phổ thành một chồng các hàng ngắn, mỗi hàng cho một bậc.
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

::: answer exr:spc-paschen
(a) $\qty{0.661}{eV}$. (b) $\qty{1875}{nm}$. (c) Có. (d) Không, nó ở trong vùng hồng ngoại.
:::

::: solution exr:spc-paschen
(a) $E_4 = -\qty{13.6}{eV}/16 = \qty{-0.850}{eV}$ và $E_3 = -\qty{13.6}{eV}/9 = \qty{-1.511}{eV}$. Photon mang $\qty{-0.850}{eV} - (\qty{-1.511}{eV}) = \qty{0.661}{eV}$. (b) Với năng lượng lấy đến bốn chữ số, $\qty{13.6}{eV} \times (1/9 - 1/16) = \qty{0.6611}{eV}$, bước sóng là $\lambda = \qty{1239.84}{eV nm}/\qty{0.6611}{eV} = \qty{1875}{nm}$. (c) Vạch ở $\qty{1875.13}{nm}$ trong không khí dài hơn khoảng $\qty{0.5}{nm}$ trong chân không. Mô hình và phép đo phù hợp đến ba chữ số, $\qty{1.88}{µm}$, trong chừng mực mà $\qty{13.6}{eV}$ cho phép. (d) Mắt nhìn thấy từ khoảng $\qty{380}{nm}$ đến $\qty{700}{nm}$. Vạch này, gần $\qty{1.9}{µm}$, nằm trong vùng hồng ngoại và không nhìn thấy được.
:::

::: answer exr:spc-ionization
(a) $\qty{91.2}{nm}$. (b) Có, với $\qty{1.9}{eV}$. (c) Xem lời giải. (d) $\qty{10.2}{eV}$.
:::

::: solution exr:spc-ionization
(a) Photon mang $0 - (\qty{-13.6}{eV}) = \qty{13.6}{eV}$, nên $\lambda = \qty{1239.84}{eV nm}/\qty{13.6}{eV} = \qty{91.2}{nm}$, trong vùng tử ngoại. (b) Photon mang $\qty{1239.84}{eV nm}/\qty{80}{nm} = \qty{15.5}{eV}$, nhiều hơn $\qty{13.6}{eV}$ cần để giải phóng electron. Electron rời đi với phần còn lại, $\qty{15.5}{eV} - \qty{13.6}{eV} = \qty{1.9}{eV}$ động năng. (c) Một nguyên tử chỉ hấp thụ một vạch nếu nó ở mức dưới của vạch đó. Các vạch Lyman bắt đầu từ mức 1, nơi mọi nguyên tử của đám mây đang ở, nên đám mây lấy chúng ra khỏi ánh sáng của ngôi sao. Các vạch Balmer bắt đầu từ mức 2, và không có nguyên tử nào ở đó để hấp thụ chúng. Các vạch Lyman tối nằm trong vùng tử ngoại, và không khí của Trái Đất che chúng khỏi một kính quang phổ trên mặt đất. (d) Trước hết nguyên tử phải lên tới mức 2, việc này cần $\qty{-3.40}{eV} - (\qty{-13.6}{eV}) = \qty{10.2}{eV}$. Chỉ một khí nóng mới có nhiều nguyên tử ở mức 2, vì thế độ mạnh của các vạch Balmer phụ thuộc vào nhiệt độ.
:::

::: answer exr:spc-mystery-lamp
(a) Gần 389, 403, 405, 408, 436, 447, 502, 546, 568, 577, 579, 580, 588, 668, 672 và $\qty{691}{nm}$. (b) Thuỷ ngân và heli. (c) Vạch đó là của heli.
:::

::: solution exr:spc-mystery-lamp
(a) Mười sáu vạch nằm gần 389, 403, 405, 408, 436, 447, 502, 546, 568, 577, 579, 580, 588, 668, 672 và $\qty{691}{nm}$. (b) Vạch lục mạnh ở $\qty{546}{nm}$, cặp vạch tím ở 405 và $\qty{408}{nm}$ và cặp vạch vàng ở 577 và $\qty{579}{nm}$ là của thuỷ ngân. Các vạch ở 447, 502 và $\qty{668}{nm}$ là của heli, và các vạch 389, 403 và 588 cũng vậy. Không có vạch đỏ ở $\qty{656}{nm}$ và không có vạch ở $\qty{486}{nm}$, nên không có hiđrô. (c) Natri có cặp vạch ở 589,0 và $\qty{589.6}{nm}$ và không có vạch mạnh nào khác trong vùng nhìn thấy. Một số đọc với sai số $\qty{2}{nm}$ tự nó không phân biệt được 587,6 với 589,0, nhưng các vạch heli ở 447, 502 và $\qty{668}{nm}$ đi cùng với vạch vàng, và heli có một vạch ở $\qty{587.56}{nm}$. Vạch vàng là của heli, tức vạch D3 của @sec:spc-sun-lines.
:::

::: answer exr:spc-kirchhoff-cloud
1: một quang phổ hấp thụ. 2: một quang phổ phát xạ. 3: một quang phổ liên tục.
:::

::: solution exr:spc-kirchhoff-cloud
Người quan sát 1 thấy ngôi sao nóng qua lớp khí nguội hơn: quang phổ liên tục của ngôi sao với các vạch tối của khí, tức một quang phổ hấp thụ, theo định luật thứ ba. Người quan sát 2 thấy khí trên nền trời tối. Ánh sáng của ngôi sao nung nóng khí, nên khí nóng hơn nền trời tối phía sau nó, và cho các vạch sáng, tức một quang phổ phát xạ, theo định luật thứ hai. Người quan sát 3 thấy ngôi sao mà không có khí chắn đường: một quang phổ liên tục, theo định luật thứ nhất, chỉ với các vạch do chính các lớp ngoài của ngôi sao thêm vào.
:::

::: answer exr:spc-sodium-lamp
(a) $\qty{5.34e19}{}$ photon mỗi giây. (b) Khoảng $\qty{8.3e11}{}$ photon mỗi giây. (c) Xem lời giải.
:::

::: solution exr:spc-sodium-lamp
(a) Mỗi photon mang $\qty{3.372e-19}{J}$, nên mỗi giây đèn phát ra $\qty{18}{J}/\qty{3.372e-19}{J} = \qty{5.34e19}{}$ photon. (b) Ở khoảng cách $\qty{10}{m}$, các photon trải trên một mặt cầu có diện tích $4\pi \times (\qty{10}{m})^2 = \qty{1257}{m^2}$, nên mỗi giây mỗi mét vuông nhận $\qty{5.34e19}{}/1257 = \qty{4.25e16}{}$ photon. Đồng tử có diện tích $\pi \times (\qty{2.5e-3}{m})^2 = \qty{1.96e-5}{m^2}$, và mỗi giây có $\qty{4.25e16}{} \times 1{,}96 \times 10^{-5} = \qty{8.3e11}{}$ photon đi vào nó. (c) Mỗi giây có gần một triệu triệu photon tới mắt. Mắt không tách riêng được từng photon, và số photon thay đổi quá ít từ lúc này sang lúc khác nên sự thay đổi không hiện ra.
:::

::: answer exr:spc-helium-mass
(a) $0{,}08204$ nguyên tử heli cho mỗi nguyên tử hiđrô, tức là 12,2 nguyên tử hiđrô cho mỗi nguyên tử heli. (b) $Y/X = 0{,}3258$. (c) $X = 0{,}7438$ và $Y = 0{,}2423$.
:::

::: hint exr:spc-helium-mass
(a) Heli có $10^{10{,}914 - 12} = 10^{-1{,}086}$ nguyên tử trên mỗi nguyên tử hiđrô. (b) Tỉ số khối lượng bằng tỉ số số nguyên tử nhân với tỉ số khối lượng của một nguyên tử. (c) Viết $Y = (Y/X)\,X$, để có $X\,(1 + Y/X) = 1 - Z$.
:::

::: solution exr:spc-helium-mass
(a) $10^{-1{,}086} = 0{,}08204$ nguyên tử heli trên mỗi nguyên tử hiđrô, hay $1/0{,}08204 = 12{,}2$ nguyên tử hiđrô trên mỗi nguyên tử heli. (b) $Y/X = 0{,}08204 \times 3{,}971 = 0{,}3258$. (c) $X = (1 - 0{,}0139)/(1 + 0{,}3258) = 0{,}9861/1{,}3258 = 0{,}7438$, và $Y = 0{,}9861 - 0{,}7438 = 0{,}2423$. Đây là các giá trị của @sec:spc-sun-lines, đúng như phải thế: Asplund và các cộng sự đã tìm độ phổ biến của heli từ $Y$ theo cùng cách này. (d) Trong mỗi $1 + 0{,}08204 = 1{,}08204$ nguyên tử, có 1 nguyên tử là hiđrô, nên $1/1{,}08204 = 0{,}924$, tức 92,4 phần trăm. Heli chiếm 7,6 phần trăm số nguyên tử nhưng 24 phần trăm khối lượng, vì mỗi nguyên tử heli nặng gấp bốn lần.
:::

::: answer exr:spc-earth-orbit
(a) Về phía ngôi sao ở D, ra xa nó ở B. (b) $\qty{0.0652}{nm}$, về phía lam ở D và về phía đỏ ở B. (c) $\qty{20.0}{km/s}$ ở A, $\qty{49.8}{km/s}$ ở B, $\qty{20.0}{km/s}$ ở C và $\qty{-9.8}{km/s}$ ở D.
:::

::: solution exr:spc-earth-orbit
(a) Ngôi sao ở xa, nên đường đến nó có cùng một hướng từ mọi chỗ trên quỹ đạo. Ở A và ở C, Trái Đất chuyển động vuông góc với đường đó. Ở D nó chuyển động dọc theo mũi tên, thẳng về phía ngôi sao, và ở B thẳng ra xa nó. (b) Theo @eq:spc-radial-velocity độ dịch là $\Delta\lambda = \lambda_0 v/c = \qty{656.28}{nm} \times \qty{29.8}{km/s}/\const[4]{c} = \qty{0.0652}{nm}$. (c) Vận tốc xuyên tâm đo được là tốc độ tăng của khoảng cách từ Trái Đất đến ngôi sao. Ở A và C Trái Đất không thêm gì, nên nó là $\qty{20.0}{km/s}$. Ở B Trái Đất đi ra xa ngôi sao và cộng thêm tốc độ của nó: $\qty{20.0}{km/s} + \qty{29.8}{km/s} = \qty{49.8}{km/s}$. Ở D nó trừ đi tốc độ đó: $\qty{20.0}{km/s} - \qty{29.8}{km/s} = \qty{-9.8}{km/s}$. Ở D ngôi sao thậm chí có vẻ lại gần. (d) Chuyển động của Trái Đất làm giá trị đo được thay đổi đến $\qty{29.8}{km/s}$ trong một năm, nhiều hơn vận tốc xuyên tâm của nhiều ngôi sao. Khi đã hiệu chỉnh về Mặt Trời, hai số đo lấy cách nhau nhiều tháng có thể so sánh được với nhau.
:::

::: answer exr:spc-resolving-speed
(a) $v = c/R$. (b) $\qty{3.0e2}{km/s}$ và $\qty{3.0}{km/s}$. (c) Khoảng $7{,}5 \times 10^4$.
:::

::: solution exr:spc-resolving-speed
(a) Theo @eq:spc-radial-velocity một độ dịch $\Delta\lambda = \lambda/R$ cần $v = c\,\Delta\lambda/\lambda = c/R$. Bước sóng bị triệt tiêu. (b) $\const[4]{c}/1000 = \qty{3.0e2}{km/s}$, và $\const[4]{c}/100\,000 = \qty{3.0}{km/s}$. (c) Hai vạch phải khác nhau ít nhất $\lambda/R$, nên $R \ge \qty{656.28}{nm}/\qty{0.0088}{nm} = 7{,}5 \times 10^4$. Trong thực tế các nhà thiên văn tìm tâm của một vạch đến một phần nhỏ độ rộng của nó, nên họ đo được những tốc độ nhỏ hơn $c/R$ nhiều.
:::

::: answer exr:spc-galaxy-lines
(a) $z = 0{,}01501$ từ K và $0{,}01500$ từ H. (b) $\qty{4.50e3}{km/s}$ từ mỗi vạch. (c) Khoảng $\qty{8}{km/s}$ cho mỗi vạch; hai vạch phù hợp nhau. (d) Ở $\qty{666.12}{nm}$.
:::

::: solution exr:spc-galaxy-lines
(a) Theo @eq:spc-redshift, $z = (\qty{399.27}{nm} - \qty{393.366}{nm})/\qty{393.366}{nm} = 0{,}01501$ với K, và $z = (\qty{402.80}{nm} - \qty{396.847}{nm})/\qty{396.847}{nm} = 0{,}01500$ với H. (b) $v_\mathrm{r} = c z$ cho $\qty{4499.6}{km/s}$ từ K và $\qty{4497.1}{km/s}$ từ H, cả hai đều là $\qty{4.50e3}{km/s}$. (c) Một số đọc lệch $\qty{0.01}{nm}$ làm tốc độ thay đổi $\const[4]{c} \times \qty{0.01}{nm}/\qty{393.4}{nm} = \qty{7.6}{km/s}$, và gần như vậy với H. Hai tốc độ khác nhau $\qty{2.5}{km/s}$, nhỏ hơn mức đó, nên chúng phù hợp nhau. (d) Với $z$ trung bình $= 0{,}01500$, H$\alpha$ ở $\qty{656.28}{nm} \times 1{,}01500 = \qty{666.12}{nm}$, trong vùng đỏ, cách chỗ của nó khi đứng yên $\qty{9.84}{nm}$.
:::

::: answer exr:spc-binary
(a) $P = \qty{4.0}{d}$, $\gamma = \qty{+12}{km/s}$, $K_\mathrm{A} = \qty{55}{km/s}$, $K_\mathrm{B} = \qty{110}{km/s}$. (b) Sao A, nặng gấp đôi sao B. (c) $a = \qty{0.0607}{au}$. (d) $M_\mathrm{A} = 1{,}24\,M_\odot$ và $M_\mathrm{B} = 0{,}62\,M_\odot$. (e) $\qty{0.361}{nm}$.
:::

::: solution exr:spc-binary
(a) Hai đường cong lặp lại sau mỗi $\qty{4.0}{d}$ và dao động quanh đường đứt nét ở $\qty{+12}{km/s}$. Sao A dao động từ khoảng $\qty{-43}{km/s}$ đến $\qty{+67}{km/s}$, nên $K_\mathrm{A} = \qty{55}{km/s}$; sao B từ khoảng $\qty{-98}{km/s}$ đến $\qty{+122}{km/s}$, nên $K_\mathrm{B} = \qty{110}{km/s}$. Đây là các giá trị của mô phỏng; số đọc từ hình sai khác trong vòng vài km/s. (b) Sao nặng hơn ở gần khối tâm hơn và chuyển động chậm hơn, nên $M_\mathrm{A}/M_\mathrm{B} = K_\mathrm{B}/K_\mathrm{A} = 2$. (c) Hai bán kính cộng lại bằng khoảng cách giữa hai sao: $a = (K_\mathrm{A} + K_\mathrm{B}) P/(2\pi) = \qty{165}{km/s} \times \qty{3.456e5}{s}/(2\pi) = \qty{9.076e6}{km} = \qty{0.06067}{au}$. (d) Với $P = 4{,}0/365{,}25 = \qty{0.010951}{yr}$, định luật của @ex:binary-masses cho $(M_\mathrm{A} + M_\mathrm{B})/M_\odot = 0{,}06067^3/0{,}010951^2 = 1{,}86$. Hai phần ba trong đó là A: $M_\mathrm{A} = 1{,}24\,M_\odot$ và $M_\mathrm{B} = 0{,}62\,M_\odot$. Nếu quỹ đạo nghiêng so với đường ngắm, các vận tốc xuyên tâm nhỏ hơn tốc độ thật, và khối lượng thật lớn hơn. (e) Khi đó hai vận tốc xuyên tâm khác nhau $K_\mathrm{A} + K_\mathrm{B} = \qty{165}{km/s}$, nên hai vạch cách nhau $\qty{656.28}{nm} \times \qty{165}{km/s}/\const[4]{c} = \qty{0.361}{nm}$.
:::

::: answer exr:spc-sun-synodic
(b) $\qty{0.139}{km/s}$. (d) $T_\mathrm{sid} = \qty{23.6}{d}$, ngắn hơn $\qty{1.6}{d}$.
:::

::: hint exr:spc-sun-synodic
(a) Các đường từ Trái Đất đến hai mép hợp với đường đến tâm các góc nhỏ $+R_\odot/d$ và $-R_\odot/d$. Tìm thành phần vận tốc của Trái Đất dọc theo mỗi đường. (c) Nhìn Mặt Trời và Trái Đất trong một hệ quy chiếu quay cùng với đường từ Mặt Trời đến Trái Đất.
:::

::: solution exr:spc-sun-synodic
(a) Vận tốc của Trái Đất vuông góc với đường đến tâm Mặt Trời. Đường đến một mép lệch khỏi nó một góc nhỏ $R_\odot/d$, nên thành phần của $v_\mathrm{E}$ dọc theo nó là $v_\mathrm{E} \sin(R_\odot/d) = v_\mathrm{E} R_\odot/d$. Trái Đất tiến về phía một mép và ra xa mép kia, điều này cộng thêm $\mp v_\mathrm{E} R_\odot/d$ vào vận tốc xuyên tâm của chúng. Nhìn từ phía bắc, cả quỹ đạo lẫn sự quay của Mặt Trời đều ngược chiều kim đồng hồ. Khi đó Trái Đất tiến về phía mép đang đi ra xa nó, nên cả hai mép có vẻ chậm hơn một lượng $v_\mathrm{E} R_\odot/d$. (b) Trái Đất đi được $2\pi d$ trong một năm, nên $v_\mathrm{E} = 2\pi d/(\qty{1}{yr})$ và $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr}) = 2\pi \times \const{R_sun}/(\qty{3.156e7}{s}) = \qty{0.139}{km/s}$. (c) Hai mép cho tốc độ $v - 2\pi R_\odot/(\qty{1}{yr})$, trong đó $v = 2\pi R_\odot/T_\mathrm{sid}$ là tốc độ so với các sao. Chia $2\pi R_\odot$ cho tốc độ đó: $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/(\qty{1}{yr})$. Đó là chu kì trong hệ quy chiếu quay cùng Trái Đất, cũng là hệ thức giữa ngày mặt trời và ngày sao. (d) $1/T_\mathrm{sid} = 1/\qty{25.2}{d} + 1/\qty{365.25}{d}$ cho $T_\mathrm{sid} = \qty{23.6}{d}$.
:::

## Thí nghiệm: một kính quang phổ bằng đĩa DVD

::: answer exr:spc-lab-grating
(a) $\alpha = \qty{33.37}{°}$. (b) Ở $\qty{-8.63}{°}$ và $\qty{8.63}{°}$, cách nhau 910 điểm ảnh. (c) Không, cách nhau khoảng 30 điểm ảnh.
:::

::: solution exr:spc-lab-grating
(a) Cách tử có $d = \qty{1000}{nm}$. Dọc theo pháp tuyến $\theta = 0$, nên @eq:spc-lab-oblique với $m = 1$ cho $\sin\alpha = \qty{550}{nm}/\qty{1000}{nm} = 0{,}55$ và $\alpha = \qty{33.37}{°}$. (b) Với $\qty{400}{nm}$, $\sin\theta = 0{,}400 - 0{,}55 = -0{,}15$ và $\theta = \qty{-8.63}{°}$. Với $\qty{700}{nm}$, $\sin\theta = 0{,}15$ và $\theta = \qty{8.63}{°}$. Theo @eq:spc-lab-pixel chúng rơi cách trục $3000 \times \tan\qty{8.63}{°} = 455$ điểm ảnh về hai phía, cách nhau 910 điểm ảnh. Đĩa DVD trải cùng khoảng này trên 1245 điểm ảnh, vì các vạch của nó gần nhau hơn. (c) Bậc hai của $\qty{380}{nm}$ có $\sin\theta = 2 \times 0{,}380 - 0{,}55 = 0{,}21$, nên $\theta = \qty{12.12}{°}$. Bậc một của $\qty{750}{nm}$ có $\sin\theta = 0{,}75 - 0{,}55 = 0{,}20$, nên $\theta = \qty{11.54}{°}$. Bậc hai bắt đầu xa hơn đầu đỏ của bậc một $\qty{0.58}{°}$, khoảng 30 điểm ảnh, nên hai bậc không chồng lên nhau. Một camera ghi được ánh sáng trên $\qty{760}{nm}$ sẽ thấy chúng chồng lên nhau, vì bậc một của $2 \times \qty{380}{nm}$ rơi đúng vào bậc hai của $\qty{380}{nm}$.
:::

::: answer exr:spc-lab-helium
(a) $\qty{447.79}{nm} \pm \qty{0.35}{nm}$, $\qty{501.98}{nm} \pm \qty{0.31}{nm}$, $\qty{587.41}{nm} \pm \qty{0.37}{nm}$ và $\qty{669.43}{nm} \pm \qty{0.52}{nm}$. (b) Ba vạch đầu phù hợp trong phạm vi hai độ lệch chuẩn, vạch cuối thì không. (c) Nó nằm ngoài vạch thuỷ ngân cuối cùng, nơi phép hiệu chuẩn cong đi. (d) Có.
:::

::: solution exr:spc-lab-helium
(a) Hình cho các điểm ảnh 1690, 1912, 2262 và 2598. Với vạch đầu, $x - \bar{x} = 1690 - 1938{,}8 = -248{,}8$, nên theo @eq:spc-lab-line $\lambda = \qty{508.519}{nm} - \qty{0.24410}{nm} \times 248{,}8 = \qty{447.79}{nm}$. Theo @eq:spc-lab-sigma, $\sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (248{,}8 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.120}{nm^2}$, và $\sigma_\lambda = \qty{0.35}{nm}$. Ba vạch kia tính theo cùng cách, với $x - \bar{x} = -26{,}8$, $323{,}2$ và $659{,}2$ điểm ảnh.

(b) Hiệu so với NIST là $\qty{0.64}{nm}$, $\qty{0.41}{nm}$, $\qty{-0.15}{nm}$ và $\qty{1.61}{nm}$, tức 1,8, 1,3, 0,4 và 3,1 độ lệch chuẩn. Ba vạch đầu phù hợp trong phạm vi hai độ lệch chuẩn. Vạch cuối thì không.

(c) Vạch ở $\qty{667.8}{nm}$ nằm xa ngoài vạch thuỷ ngân đỏ nhất ở $\qty{579.1}{nm}$. Ở đó phép hiệu chuẩn thật cong khỏi đường thẳng, vì một điểm ảnh ứng với $(d/f)\cos^3\theta$. Trong mô hình của thí nghiệm, đường thẳng đọc dài hơn $\qty{1.86}{nm}$ ở $\qty{667.8}{nm}$. Trừ đi độ cong này, hiệu là $\qty{1.61}{nm} - \qty{1.86}{nm} = \qty{-0.25}{nm}$, và phù hợp. @eq:spc-lab-sigma bỏ qua độ cong, nên nó cho một độ bất định quá nhỏ với một vạch nằm ngoài các vạch thuỷ ngân.

(d) Vạch vàng của heli, D3 ở $\qty{587.562}{nm}$, cách D2 ở $\qty{588.995}{nm}$ một khoảng $\qty{1.433}{nm}$. Đó là $1{,}433/0{,}244 = 5{,}9$ điểm ảnh, lớn hơn độ rộng của một vạch, khoảng 4 điểm ảnh, nên bức ảnh cho thấy hai vạch. Trong cùng một bức ảnh, hai vạch dùng cùng phép hiệu chuẩn ở gần cùng một điểm ảnh, nên chỉ hai sai số đọc ảnh hưởng đến khoảng cách giữa chúng: $\sigma = \qty{0.244}{nm} \times \sqrt{2} = \qty{0.35}{nm}$. Các số đọc 2262 và 2268 cho $6 \times \qty{0.24410}{nm} = \qty{1.46}{nm} \pm \qty{0.35}{nm}$, phù hợp với NIST.
:::

::: answer exr:spc-lab-doppler
(a) $\qty{111.5}{km/s}$. (b) 0,018 điểm ảnh. (c) 0,27 điểm ảnh; cỡ một trăm bức ảnh, với điện thoại giữ yên tốt hơn nhiều so với $\qty{0.005}{°}$.
:::

::: hint exr:spc-lab-doppler
(a) Đặt độ dịch $\lambda v_\mathrm{r}/c$ bằng bước $k$ của một điểm ảnh. (c) Trung bình của $N$ số đọc, mỗi số có sai số $\sigma$, có sai số $\sigma/\sqrt{N}$.
:::

::: solution exr:spc-lab-doppler
(a) Một điểm ảnh là $k = \qty{0.2441}{nm}$, nên $v_\mathrm{r} = c\,k/\lambda = \const{c} \times \qty{0.2441}{nm}/\qty{656.279}{nm} = \qty{111.5}{km/s}$. (b) $\qty{2}{km/s}$ là $2/111{,}5 = 0{,}018$ điểm ảnh, nhỏ hơn nhiều so với độ rộng của một vạch. Không bức ảnh đơn lẻ nào cho thấy nó. (c) Độ dịch là $\qty{656.279}{nm} \times \qty{29.8}{km/s}/\const{c} = \qty{0.0652}{nm}$, tức $0{,}0652/0{,}2441 = 0{,}27$ điểm ảnh. Một phần ba của nó là 0,089 điểm ảnh, nên $1/\sqrt{N} = 0{,}089$ và $N = 126$, cỡ một trăm bức ảnh. Một góc xoay $\Delta\theta$ của điện thoại dời mọi vạch đi $f\,\Delta\theta$ điểm ảnh, nên chính độ dịch, 0,27 điểm ảnh, ứng với một góc xoay $0{,}27/3000 = \qty{9e-5}{rad}$, tức $\qty{0.005}{°}$. Giữa các bức ảnh, điện thoại phải giữ yên tốt hơn nhiều so với góc này, hoặc mỗi bức ảnh cần đèn thuỷ ngân riêng cho một phép hiệu chuẩn mới.
:::
