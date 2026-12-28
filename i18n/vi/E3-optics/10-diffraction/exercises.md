---
title: Bài tập
source: content/E3-optics/10-diffraction/exercises.md
source_hash: "4c6ad277"
translator: agent
reviewed_by: ""
---

## Huygens và Fresnel

::: exercise exr:dif-far-distance {level=1 kind=computation}
Tìm khoảng cách $b^2/\lambda$ mà mỗi lỗ cần để trường xa bắt đầu. (a) Khe rộng \qty{0.50}{mm} trong ánh sáng lục \qty{532}{nm}. Tìm thêm số Fresnel của khe trên màn cách \qty{1.0}{m}. (b) Gương kính thiên văn đường kính \qty{8.2}{m}, ở \qty{550}{nm}. (c) Chảo ăng ten vô tuyến đường kính \qty{25}{m}, ở bước sóng \qty{21}{cm} của vạch hiđrô.
:::

::: exercise exr:dif-edge-phase {level=2 kind=derivation}
Một khe dài có nửa độ rộng $b$ được chiếu vuông góc. Điểm $P$ nằm trên trục ở khoảng cách $L$. (a) Với $b \ll L$, chứng minh rằng đường đi từ một mép khe tới $P$ dài hơn đường đi từ giữa khe khoảng $b^2/(2L)$. (b) Chứng minh rằng lượng này bằng $N_\mathrm{F}\lambda/2$. (c) Ảnh nhiễu xạ xa là mô hình tốt khi pha của các sóng con ở mép, vượt quá pha của sóng con ở giữa, nhỏ hơn $\pi/4$. Tìm số Fresnel lớn nhất để điều này đúng. (d) Tìm khoảng cách mà điều này đòi hỏi với khe rộng \qty{0.10}{mm} trong ánh sáng \qty{650}{nm}.
:::

::: exercise exr:dif-slit-eye {level=2 kind=context}
Cầm một khe rộng \qty{0.20}{mm} sát trước mắt, và nhìn qua khe một ngọn đèn đường natri ở xa, \qty{589}{nm}. Mắt bạn điều tiết vào ngọn đèn. (a) Giải thích vì sao màng lưới cho thấy ảnh nhiễu xạ xa của khe, dù khe ở sát mắt. (b) Tìm góc mà vân sáng giữa chiếm, tính bằng phút cung, và so sánh với Mặt Trăng, rộng khoảng $31'$. (c) Mắt rút gọn của Chương 4 có \qty{16.7}{mm} giữa thấu kính và màng lưới. Tìm độ rộng của vân sáng giữa trên màng lưới.
:::

## Nhiễu xạ qua một khe

::: exercise exr:dif-zeros-width {level=1 kind=computation}
Laser lục \qty{532}{nm} chiếu vào một khe, và bức tường đặt cách \qty{3.00}{m}. Hai điểm không bậc ba cách nhau \qty{95.8}{mm}. (a) Tìm độ rộng của khe. (b) Thước dây có cùng sai số cho cả hai cặp điểm không. Giải thích vì sao các điểm không bậc ba cho độ rộng tốt hơn các điểm không bậc một.
:::

::: exercise exr:dif-side-maxima {level=2 kind=derivation}
(a) Chứng minh rằng đỉnh của các vân sáng phụ của @eq:dif-slit nằm ở chỗ $\tan\beta = \beta$. (b) @fig:dif-exr-side-maxima vẽ cả hai vế của phương trình này. Bắt đầu từ $\beta = 1{,}5\pi$, và lặp lại bước $\beta \to \pi + \arctan\beta$ cho tới khi giá trị ổn định. Làm tương tự với vân sáng phụ thứ hai, với $\beta \to 2\pi + \arctan\beta$. (c) Tìm độ rọi năng lượng của mỗi đỉnh. (d) So sánh với $1/[(m + 1/2)\pi]^2$, giá trị ở điểm giữa của hai điểm không.

::: figure fig:dif-exr-side-maxima {fig=e3-10-exr-side-maxima width=0.75}
Các đường cong $\tan\beta$ và $\beta$ theo $\beta/\pi$, từ 0 tới 3. Chúng cắt nhau ở đỉnh của các vân sáng phụ của khe, hơi trước $1{,}5\pi$ và $2{,}5\pi$.
:::
:::

::: exercise exr:dif-rectangle-hole {level=1 kind=computation}
Một lỗ chữ nhật rộng \qty{0.30}{mm} và cao \qty{0.10}{mm}. Ánh sáng của laser \qty{633}{nm} đi qua lỗ và rơi lên bức tường cách \qty{1.5}{m}. (a) Tìm độ rộng và chiều cao của đốm sáng giữa. (b) Phác họa ảnh nhiễu xạ, và cho biết hàng đốm dài hơn theo hướng nào.
:::

::: exercise exr:dif-double-slit {level=2 kind=computation}
Hai khe, mỗi khe rộng $a = \qty{0.040}{mm}$, có tâm cách nhau $d = \qty{0.120}{mm}$. Ánh sáng đỏ \qty{650}{nm} chiếu vào hai khe, và bức tường đặt cách \qty{2.0}{m}. Ảnh nhiễu xạ là các vân của Chương 7 nhân với ảnh nhiễu xạ của một khe:
$$ I = I_0\cos^2\left(\frac{\pi d\sin\theta}{\lambda}\right)\left(\frac{\sin\beta}{\beta}\right)^2 . $$
(a) Tìm khoảng cách giữa hai vân liền nhau. (b) Tìm độ rộng của vân sáng giữa của một khe. (c) Chứng minh rằng các vân bậc $\pm 3$ bị mất. (d) Đếm số vân sáng bên trong vân sáng giữa.

::: figure fig:dif-exr-double-slit {fig=e3-10-exr-double-slit width=0.75}
Ảnh nhiễu xạ của hai khe rộng \qty{0.040}{mm} có tâm cách nhau \qty{0.120}{mm}, trên bức tường cách \qty{2.0}{m} trong ánh sáng \qty{650}{nm}. Đường nét đứt là ảnh nhiễu xạ của một khe, và các vân lấp đầy bên trong đường đó.
:::
:::

::: exercise exr:dif-oblique {level=3 kind=derivation}
Sóng phẳng tới một khe rộng $a$ dưới góc $\theta_\mathrm{i}$ so với pháp tuyến của khe (@fig:dif-exr-oblique). (a) Chứng minh rằng các điểm không của ảnh nhiễu xạ xa nằm ở chỗ $a(\sin\theta - \sin\theta_\mathrm{i}) = m\lambda$, với $m = \pm 1, \pm 2, \ldots$ (b) Tìm hướng của tâm ảnh nhiễu xạ. (c) Lấy $a = \qty{0.10}{mm}$, $\lambda = \qty{650}{nm}$ và $\theta_\mathrm{i} = 30^\circ$. Tìm góc của hai điểm không thứ nhất, và độ rộng góc của vân sáng giữa. So sánh với độ rộng khi tới vuông góc. (d) Giải thích sự khác nhau bằng độ rộng của khe nhìn từ hướng của chùm tia.

::: figure fig:dif-exr-oblique {fig=e3-10-exr-oblique width=0.75}
Sóng phẳng tới một khe rộng $a$ dưới góc $\theta_\mathrm{i}$ so với pháp tuyến của khe. Ánh sáng rời khe dưới góc $\theta$. Sóng tới mép trên của khe muộn hơn mép dưới.
:::
:::

## Lỗ tròn

::: exercise exr:dif-binary {level=1 kind=computation}
Hai ngôi sao của một sao đôi cách nhau $0{,}80''$ trên bầu trời. Tìm kính thiên văn nhỏ nhất tách được chúng theo tiêu chuẩn Rayleigh ở \qty{550}{nm}.
:::

::: exercise exr:dif-moon-laser {level=2 kind=context}
Một đài quan sát gửi các xung ánh sáng lục \qty{532}{nm} qua kính thiên văn đường kính \qty{3.5}{m} tới các gương phản xạ trên Mặt Trăng, cách \qty{384400}{km}. (a) Tìm đường kính của vân tối thứ nhất của chùm tia trên Mặt Trăng, nếu chỉ có nhiễu xạ làm chùm loe ra. (b) Không khí làm chùm loe ra cỡ $1''$. Tìm độ rộng của vệt sáng trên Mặt Trăng, và cho biết hiệu ứng nào quan trọng hơn. (c) Một bộ phản xạ trên Mặt Trăng gồm các gương phản xạ góc cỡ \qty{3.8}{cm}. Tìm đường kính của vân tối thứ nhất của ánh sáng mà một gương phản xạ góc gửi về Trái Đất. Giải thích vì sao chỉ vài photon của mỗi xung quay về được kính thiên văn.
:::

::: exercise exr:dif-microscope {level=3 kind=derivation}
Vật kính của kính hiển vi thu ánh sáng từ một điểm của vật trong một hình nón có nửa góc ở đỉnh $\alpha$ (@fig:dif-exr-microscope). (a) Thấu kính đường kính $D$ hội tụ ánh sáng ở khoảng cách $f$, trong không khí. Chứng minh rằng vân tối thứ nhất ở tiêu điểm có bán kính $0{,}61\lambda/\tan\alpha$, với $\tan\alpha = D/(2f)$. (b) Khoảng giữa vật và thấu kính được lấp đầy dầu có chiết suất $n$. Giải thích vì sao bán kính trở thành $0{,}61\lambda/(n\sin\alpha)$, với $\sin\alpha$ thay cho $\tan\alpha$ ở vật kính tốt. (c) Tìm giới hạn ở \qty{550}{nm} với $\mathrm{NA} = 0{,}25$; 0,65 và 1,40. (d) Các vi khuẩn nhỏ nhất có kích thước cỡ \qty{0.2}{\micro m}. Kính hiển vi quang học có cho thấy hình dạng của chúng không?

::: figure fig:dif-exr-microscope {fig=e3-10-exr-microscope width=0.75}
Vật kính của kính hiển vi đặt trên một điểm của vật, với dầu giữa lá kính phủ và thấu kính. Ánh sáng mà thấu kính thu vào lấp đầy một hình nón có nửa góc ở đỉnh $\alpha$. Cho ánh sáng đi ngược lại, cùng hình nón đó hội tụ lên mặt phẳng vật.
:::
:::

::: exercise exr:dif-pupil-cones {level=2 kind=context}
Trong ánh sáng mạnh, đồng tử của mắt co lại còn khoảng \qty{2.0}{mm}. Mắt rút gọn có \qty{16.7}{mm} từ thấu kính tới màng lưới, và các tế bào nón ở giữa điểm vàng cách nhau \qty{2.4}{\micro m}. Lấy \qty{550}{nm}. (a) Tìm góc Rayleigh của mắt, tính bằng phút cung, và bán kính của đĩa Airy trên màng lưới. (b) Họa tiết mảnh nhất mà các tế bào nón báo về có chu kì bằng hai tế bào nón. Tìm đồng tử có đĩa Airy với bán kính này. (c) Giải thích vì sao đồng tử rộng hơn thế nhiều không giúp bạn thấy chi tiết mảnh hơn.
:::

## Sợi tóc và lỗ

::: exercise exr:dif-wire {level=1 kind=computation}
Một sợi dây câu cá được dán ngang qua chùm sáng của bút laser đỏ \qty{650}{nm} (@fig:dif-exr-wire). Trên bức tường cách \qty{3.00}{m}, hai khoảng tối thứ tư ở hai bên cách nhau \qty{97.5}{mm}. Tìm độ dày của sợi dây, và so sánh với con số \qty{0.16}{mm} ghi trên cuộn dây.

::: figure fig:dif-exr-wire {fig=e3-10-exr-wire width=0.75}
Ảnh nhiễu xạ của sợi dây câu cá trên bức tường cách \qty{3.00}{m} trong ánh sáng \qty{650}{nm}, tính toán, với chùm sáng đi thẳng ở giữa. Hai khoảng tối bậc 4 ở hai bên được đánh dấu.
:::
:::

::: exercise exr:dif-corona {level=2 kind=context}
Một đám mây mỏng gồm các giọt nước có kích thước gần như nhau trôi qua trước Mặt Trăng. Khi đó quanh Mặt Trăng hiện ra quầng nhiễu xạ, một bộ vành màu nằm sát quanh nó (@fig:dif-exr-corona). Theo nguyên lí Babinet, mỗi giọt nước đóng vai trò như một lỗ tròn có cùng đường kính $d$. (a) Vân tối thứ nhất của ánh sáng đỏ \qty{650}{nm} cách tâm Mặt Trăng $2{,}0^\circ$. Tìm $d$. (b) Tìm góc của vân tối thứ nhất của ánh sáng xanh lam \qty{450}{nm}. (c) Giải thích vì sao mép ngoài của đĩa sáng quanh Mặt Trăng có màu đỏ. (d) Giải thích vì sao đám mây gồm các giọt nước đủ mọi kích thước không cho thấy vành nào.

::: figure fig:dif-exr-corona {fig=e3-10-exr-corona width=0.75}
Ảnh nhiễu xạ Airy của các giọt nước đường kính \qty{22.7}{\micro m}, trong ánh sáng xanh lam, lục và đỏ, theo góc tính từ tâm Mặt Trăng, tính toán. Các vân tối của ánh sáng xanh lam nằm gần tâm nhất.
:::
:::

## Nhiễu xạ Fresnel

::: exercise exr:dif-zone-count {level=1 kind=computation}
Một lỗ tròn đường kính \qty{2.0}{mm} được chiếu bằng ánh sáng lục \qty{550}{nm}. Xét một điểm trên trục của lỗ ở \qty{0.50}{m}, \qty{1.0}{m} và \qty{2.0}{m}. Với mỗi điểm, tìm số đới Fresnel trong lỗ và độ rọi năng lượng so với chùm sáng không bị chắn.
:::

::: exercise exr:dif-pinhole-camera {level=2 kind=context}
Một máy ảnh lỗ kim có lỗ đường kính $2b$ và phim đặt sau lỗ \qty{0.20}{m} (@fig:dif-exr-pinhole-camera). Lấy ánh sáng \qty{550}{nm}. (a) Các tia từ một điểm ở xa đi qua toàn bộ lỗ. Tìm bề rộng của vệt sáng mà chúng tạo ra trên phim. (b) Nhiễu xạ làm ánh sáng của điểm đó loe ra thành một đĩa Airy. Tìm đường kính của đĩa trên phim, từ @eq:dif-airy-zero. (c) Tìm lỗ mà với nó hai bề rộng bằng nhau, và so sánh bán kính của lỗ với đới Fresnel thứ nhất. (d) Giải thích vì sao lỗ lớn hơn hay nhỏ hơn đều làm ảnh nhòe hơn.

::: figure fig:dif-exr-pinhole-camera {fig=e3-10-exr-pinhole-camera width=0.75}
Độ nhòe của máy ảnh lỗ kim có phim đặt sau lỗ \qty{0.20}{m}, trong ánh sáng \qty{550}{nm}, theo đường kính của lỗ. Vệt sáng của các tia lớn dần theo lỗ, còn đĩa Airy thì co lại.
:::
:::

::: exercise exr:dif-zone-areas {level=3 kind=derivation}
Các bán kính của @eq:dif-zone-radii dùng $r \approx L + \rho^2/(2L)$. (a) Nếu bỏ bước này, đường chia thứ $n$ nằm ở chỗ $r = L + n\lambda/2$ một cách chính xác. Chứng minh rằng $\rho_n^2 = n\lambda L + n^2\lambda^2/4$. (b) Chứng minh rằng diện tích của đới thứ $n$ là $\pi\lambda L + \pi\lambda^2(2n - 1)/4$. (c) Khoảng cách trung bình từ đới tới $P$ là $L + (2n - 1)\lambda/4$. Chứng minh rằng diện tích chia cho khoảng cách này bằng $\pi\lambda$ với mọi đới. (d) Giải thích ý nghĩa của điều này đối với các phasor của các đới. Rồi cho biết thứ gì làm đường xoắn của @fig:dif-zones (b) cuộn vào trong.
:::

::: exercise exr:dif-poisson-ball {level=2 kind=computation}
Một viên bi thép đường kính \qty{5.0}{mm} treo trong chùm sáng lục rộng, \qty{532}{nm}, với màn đặt sau viên bi \qty{1.5}{m}. (a) Tìm số đới Fresnel mà viên bi che đối với điểm giữa bóng. (b) Tìm bán kính của vòng tối thứ nhất quanh vết Poisson. (c) Tìm bề rộng của đới ở vành viên bi. Viên bi của ổ bi có đủ tròn không?
:::

::: exercise exr:dif-edge-distance {level=1 kind=computation}
Một lưỡi dao cạo đặt trong chùm sáng đỏ \qty{650}{nm}. (a) Tìm khoảng cách từ vân thứ nhất tới mép bóng trên màn đặt sau lưỡi dao \qty{0.50}{m}. (b) Phải đặt màn sau lưỡi dao bao xa để khoảng cách này bằng \qty{2.0}{mm}?
:::

## Bài thực hành

::: exercise exr:dif-lab-slit {level=1 kind=computation}
Khe của @lab:dif-hair-width được làm với hai tờ giấy làm miếng đệm, nên khe rộng \qty{0.20}{mm}. (a) Tìm hệ số góc của $D_m$ theo $m$ trên bức tường cách \qty{2.00}{m}, trong ánh sáng \qty{650}{nm}. (b) Tìm khoảng cách tới bức tường mà ở đó hai khoảng tối thứ mười ở hai bên cách nhau \qty{0.50}{m}.
:::

::: exercise exr:dif-lab-tan {level=3 kind=derivation}
Mô hình của @sec:dif-hair-lab lấy $\tan\theta \approx \sin\theta$. (a) Với $\sin\theta = m\lambda/a$ và $y_m = L\tan\theta$, chứng minh rằng $D_m \approx (2\lambda L/a)\,m\,[1 + (m\lambda/a)^2/2]$ khi góc nhỏ. (b) Lấy ánh sáng \qty{650}{nm}. Tìm bậc mà ở đó số hạng hiệu chỉnh này đạt 1 phần trăm, cho sợi vải dày \qty{30}{\micro m} và cho sợi tóc dày \qty{74}{\micro m}. (c) Cho biết số hạng hiệu chỉnh làm thay đổi phép khớp đường thẳng với mười bậc như thế nào.
:::
