---
title: Bài tập
source: content/E3-optics/08-coherence/exercises.md
source_hash: "db7c562e"
translator: agent
reviewed_by: ""
---

## Đoàn sóng

::: exercise exr:coh-trains-count {level=1 kind=computation}
(a) Nguyên tử thủy ngân phát ánh sáng lục \qty{546.1}{nm} trong \qty{10}{ns}. Tìm độ dài của đoàn sóng và số dao động của trường trong đoàn sóng. (b) Trong đèn áp suất cao, va chạm làm các đoàn sóng ngắn còn \qty{1.0}{ps}. Tìm lại độ dài của đoàn sóng và số dao động.
:::

::: exercise exr:coh-mean-cos-proof {level=2 kind=derivation}
(a) Cho $\phi$ nhận mọi giá trị từ 0 tới $2\pi$ với xác suất như nhau. Chứng tỏ rằng $\langle\cos(a + \phi)\rangle = 0$ với mọi góc cố định $a$. (b) Hai nguồn có các pha độc lập $\phi_1$ và $\phi_2$. Mỗi pha nhận mọi giá trị từ 0 tới $2\pi$ với xác suất như nhau. Chứng tỏ rằng $\langle\cos(\phi_1 - \phi_2)\rangle = 0$. (c) Giả sử thay vào đó độ lệch pha của hai nguồn chỉ lang thang từ $-\pi/2$ tới $\pi/2$, với xác suất như nhau. Tìm $\langle\cos\delta\rangle$, và độ rõ của vân của hai chùm bằng nhau.
:::

::: exercise exr:coh-jump-chance {level=2 kind=derivation}
Trong mô hình với các bước nhảy ngẫu nhiên, xác suất có một bước nhảy trong khoảng thời gian ngắn bất kì $\mathrm{d}t$ là $\mathrm{d}t/\tau_0$. Xác suất này độc lập với mọi thời điểm khác. (a) Chia độ trễ $\tau$ thành $n$ bước bằng nhau. Chứng tỏ rằng xác suất không có bước nhảy nào trong $\tau$ tiến tới $e^{-\tau/\tau_0}$ khi $n$ tăng. (b) Tìm độ trễ mà ở đó độ rõ của vân ở @eq:coh-model-fringes bằng 0,50. (c) Tìm thời gian trung bình giữa các bước nhảy.
:::

::: exercise exr:coh-two-lasers {level=3 kind=context}
Hai laser heli-neon, mỗi laser chạy trên một mode với vạch rộng \qty{1}{MHz}. Tần số của chúng chênh nhau \qty{10}{MHz}. Hai chùm cắt nhau dưới góc nhỏ trên cảm biến của máy ảnh nhanh. (a) Các vân trượt đi một khoảng vân bao lâu một lần? (b) Máy ảnh cộng ánh sáng trong thời gian $T$. Chứng tỏ rằng các vân ghi được có độ rõ $\lvert\sin(\pi\Delta\nu T)/(\pi\Delta\nu T)\rvert$, với hai chùm bằng nhau có pha ổn định. (c) Tìm $T$ dài nhất cho độ rõ 0,90. Pha của mỗi laser có ổn định trong thời gian này không?
:::

## Tính kết hợp theo thời gian

::: exercise exr:coh-flat-tau {level=2 kind=derivation}
(a) Dùng $\int_{-\infty}^{\infty}(\sin^2 u/u^2)\,\mathrm{d}u = \pi$ để chứng tỏ từ @eq:coh-tau-c rằng phổ phẳng có độ rộng $\Delta\nu$ có $\tau_\mathrm{c} = 1/\Delta\nu$. (b) Chứng tỏ rằng mô hình với các bước nhảy ngẫu nhiên có $\tau_\mathrm{c} = \tau_0$. (c) Phổ dạng Lorentz có độ rộng $\Delta\nu$ có $\lvert\gamma\rvert = e^{-\pi\Delta\nu\lvert\tau\rvert}$. Tìm $\tau_\mathrm{c}$, và độ rộng phổ của mô hình với các bước nhảy ngẫu nhiên.
:::

::: exercise exr:coh-led-sources {level=1 kind=computation}
Dùng @eq:coh-length, trừ khi vạch có dạng Lorentz. Tìm độ dài kết hợp của mỗi nguồn. (a) LED lục ở \qty{525}{nm}, rộng \qty{35}{nm}. (b) Điốt laser tím ở \qty{405}{nm}, rộng \qty{1.0}{nm}. (c) Một vạch của đèn natri, dạng Lorentz rộng \qty{1.6}{GHz}. (d) Cho biết độ rộng của vạch ở câu (c) theo nanômét.
:::

::: exercise exr:coh-visibility-arms {level=2 kind=computation}
(a) Bản chia chùm không mất mát phản xạ phần $R$ của công suất và cho qua $T = 1 - R$. Chứng tỏ rằng hai chùm của giao thoa kế Michelson tới màn với cùng độ rọi năng lượng, dù $R$ bằng bao nhiêu. (b) Gương bám bụi trong một nhánh chỉ phản xạ một nửa ánh sáng. Tìm thừa số $2\sqrt{I_1I_2}/(I_1 + I_2)$. (c) Giao thoa kế Michelson này được chiếu bằng LED đỏ ở @ex:coh-red-led, coi như phổ phẳng. Tìm độ rõ của vân ở hiệu đường đi \qty{10}{\micro m}.
:::

::: exercise exr:coh-oct {level=3 kind=context}
Chụp cắt lớp kết hợp quang học chụp ảnh các lớp của mắt. Giao thoa kế Michelson gửi một chùm vào mắt và chùm kia tới gương chuyển động. Vân chỉ xuất hiện khi gương khớp với độ sâu của một lớp trong phạm vi độ dài kết hợp. Nguồn là điốt ở \qty{840}{nm} có phổ dạng Gauss rộng \qty{50}{nm}. (a) Chứng tỏ rằng phổ dạng Gauss cho $\lvert\gamma\rvert = 1/2$ ở hiệu đường đi $(2\ln 2/\pi)\,\lambda^2/\Delta\lambda$. (b) Đường bao của các vân có nửa chiều cao ở chỗ gương đã dịch chuyển một nửa hiệu đường đi này, về mỗi phía. Vậy bề rộng toàn phần của đường bao theo vị trí gương bằng hiệu đường đi ở câu (a). Tìm bề rộng này, tức độ phân giải theo độ sâu trong không khí. (c) Tìm độ phân giải theo độ sâu trong mắt, với $n = 1{,}38$. (d) Vì sao laser không dùng được ở đây?
:::

## Phổ từ vân

::: exercise exr:coh-doublet-sum {level=2 kind=derivation}
(a) Đưa hai vạch bằng nhau có số sóng $\sigma_1$ và $\sigma_2$ vào @eq:coh-interferogram. Dùng $\cos A + \cos B = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2}$ để suy ra @eq:coh-doublet. (b) Hai vạch có cường độ $a$ và $b$, với $a + b = 1$. Chứng tỏ rằng độ rõ của vân dao động giữa 1 và $\lvert a - b\rvert$. (c) Độ rõ của vân của một vạch kép dao động giữa 1 và 0,20. Tìm tỉ số cường độ của hai vạch.
:::

::: exercise exr:coh-mercury-yellow {level=1 kind=computation}
Đèn thủy ngân có hai vạch vàng, ở \qty{576.960}{nm} và \qty{579.066}{nm}. Kính lọc vàng chỉ cho qua hai vạch này. (a) Tìm $\Delta\sigma$. (b) Tìm hiệu đường đi mà ở đó các vân biến mất lần đầu. Tìm quãng gương dịch chuyển từ điểm không này sang điểm không kế tiếp. (c) Một phách chứa bao nhiêu vân?
:::

::: exercise exr:coh-ftir-co {level=2 kind=computation}
Khí cacbon monoxit hấp thụ ánh sáng hồng ngoại gần \qty{2143}{cm^{-1}} trong một dãy vạch cách nhau khoảng \qty{3.8}{cm^{-1}}. (a) Hiệu đường đi của FTIR phải đạt tới bao xa để phân giải các vạch, và gương dịch chuyển bao xa? (b) Lần quét tới hiệu đường đi \qty{0.10}{cm} cho thấy gì? (c) Lần quét ở câu (a) lấy bao nhiêu mẫu theo các vân của laser heli-neon ở \qty{632.8}{nm}?
:::

::: exercise exr:coh-cadmium {level=3 kind=derivation}
Độ rõ của các vân của vạch đỏ của đèn cadmi nóng, ở \qty{643.8}{nm}, giảm trơn theo hiệu đường đi, không có điểm không nào. Độ rõ bằng 0,50 ở hiệu đường đi \qty{4.0}{cm}. Coi vạch có dạng Gauss. (a) Tìm độ rộng $\Delta\sigma$ của vạch, và độ rộng $\Delta\lambda$ của vạch theo nanômét. (b) Tìm thời gian kết hợp và độ dài kết hợp từ @tbl:coh-tau-c. (c) Vì sao việc giảm trơn không có điểm không cho Michelson biết rằng đây là một vạch đơn?
:::

## Tính kết hợp theo không gian

::: exercise exr:coh-sun-pinhole {level=1 kind=computation}
Ánh sáng Mặt Trời đi qua lỗ tròn rộng \qty{0.20}{mm} trên tấm bìa. Hai khe đặt sau tấm bìa \qty{0.50}{m} (@fig:coh-exr-pinhole). Lấy ánh sáng lục \qty{550}{nm}. (a) Tìm góc mà lỗ chiếm, nhìn từ hai khe, và bề rộng kết hợp. (b) Tìm khoảng cách giữa hai khe mà ở đó các vân biến mất lần đầu. (c) Tìm độ rõ của vân với hai khe cách nhau \qty{0.50}{mm}.

::: figure fig:coh-exr-pinhole {fig=e3-08-exr-pinhole width=0.75}
Thí nghiệm Young với ánh sáng Mặt Trời, không theo tỉ lệ. Lỗ tròn có bề rộng $a$ trên tấm bìa cho qua một nón hẹp ánh sáng Mặt Trời. Hai khe cách nhau $d$ đặt ở khoảng cách $L$ sau tấm bìa, và màn cho thấy các vân của chúng.
:::
:::

::: exercise exr:coh-bulb-distance {level=2 kind=computation}
Bóng đèn mờ là nguồn tròn rộng \qty{5.0}{cm}. Bạn muốn có vân từ hai khe cách nhau \qty{0.50}{mm} trong ánh sáng của bóng đèn, với độ rõ ít nhất 0,50 ở \qty{550}{nm} (@fig:coh-exr-bulb). (a) Độ rõ của vân ở @eq:coh-disc giảm còn 0,50 ở $u = 2{,}215$. Tìm khoảng cách nhỏ nhất từ bóng đèn tới hai khe. (b) Lỗ kim rộng \qty{0.50}{mm}, đặt sát trước bóng đèn, thay bóng đèn làm nguồn. Tìm khoảng cách nhỏ nhất lúc này. (c) Cách bố trí nào trong hai cách cho nhiều ánh sáng hơn ở hai khe, và vì sao?

::: figure fig:coh-exr-bulb {fig=e3-08-exr-bulb width=0.75}
Bóng đèn mờ có bề rộng $b$ ở khoảng cách $R$ từ hai khe cách nhau $d$. Nhìn từ hai khe, bóng đèn chiếm góc $\theta_\mathrm{s} = b/R$.
:::
:::

::: exercise exr:coh-binary {level=2 kind=derivation}
Sao đôi gồm hai sao điểm sáng như nhau, cách nhau góc nhỏ $\alpha$. Giao thoa kế của Michelson quan sát nó với hai gương ngoài cách nhau $d$, dọc theo đường nối hai sao (@fig:coh-exr-binary). (a) Mỗi sao cho vân riêng, và độ rọi năng lượng của chúng cộng lại. Chứng tỏ rằng độ rõ của vân là $\lvert\cos(\pi d\alpha/\lambda)\rvert$. (b) Tìm khoảng cách mà ở đó các vân biến mất lần đầu, với $\alpha = 0{,}050''$ ở \qty{550}{nm}. (c) Các vân thay đổi thế nào khi $d$ tăng quá khoảng cách này? Điều đó phân biệt sao đôi với một đĩa đơn như thế nào?

::: figure fig:coh-exr-binary {fig=e3-08-exr-binary width=0.75}
Độ rõ của vân theo khoảng cách $d$ giữa hai gương ngoài. Một đường cong ứng với sao đôi gồm hai điểm như nhau cách nhau $\alpha$. Đường kia ứng với đĩa đều có đường kính góc $\alpha$. Sao đôi cho các vân biến mất rồi trở lại. Đĩa cho các vân vẫn yếu sau điểm không đầu tiên.
:::
:::

::: exercise exr:coh-chara {level=3 kind=context}
Hệ CHARA trên núi Wilson kết hợp ánh sáng của các kính thiên văn cách nhau tới \qty{331}{m}, trong vùng hồng ngoại gần \qty{1.65}{\micro m} (@fig:coh-exr-array). (a) Tìm đĩa đều nhỏ nhất có vân biến mất lần đầu ở đường cơ sở này. Cho góc của đĩa theo radian và theo phần nghìn giây cung. (b) Ngôi sao giống Mặt Trời, đường kính \qty{1.39e9}{m}, có thể ở xa bao nhiêu mà vẫn chiếm góc này? Cho khoảng cách theo parsec. (c) Ánh sáng đi qua kính lọc từ \qty{1.50}{\micro m} tới \qty{1.80}{\micro m}. Tìm độ dài kết hợp. Vì sao hai đường đi, từ ngôi sao qua mỗi kính thiên văn tới điểm gặp nhau, phải bằng nhau trong phạm vi vài micrômét?

::: figure fig:coh-exr-array {fig=e3-08-exr-array width=0.75}
Hai kính thiên văn cách nhau $B$ quan sát ngôi sao ở góc $\theta$ so với phương thẳng đứng, không theo tỉ lệ. Ánh sáng tới một kính thiên văn muộn hơn, với đường đi thêm $B\sin\theta$. Đường trễ gồm các gương chuyển động thêm cùng đường đi đó vào chùm kia trước khi hai chùm gặp nhau.
:::
:::

## Đốm sáng và laser

::: exercise exr:coh-speckle-pupil {level=1 kind=computation}
Laser lục \qty{532}{nm} chiếu sáng một vết rộng \qty{5.0}{mm} trên tường. Bạn nhìn vết sáng từ khoảng cách \qty{4.0}{m}. (a) Tìm kích thước của các hạt đốm sáng mà bạn thấy trên tường trong phòng sáng, với đồng tử rộng \qty{2.0}{mm}. (b) Tìm kích thước đó trong phòng tối, với đồng tử rộng \qty{6.0}{mm}. (c) Tìm kích thước đó khi nhìn qua lỗ kim rộng \qty{0.50}{mm} đặt sát mắt. Kích thước của vết sáng có ảnh hưởng tới các hạt mà bạn thấy không?
:::

::: exercise exr:coh-speckle-stats {level=2 kind=derivation}
Tại một điểm trên màn, trường là tổng của $N$ sóng từ các mảnh nhỏ của một vết nhám. Các sóng có cùng biên độ $a$ và các pha ngẫu nhiên độc lập $\phi_k$ (@fig:coh-exr-phasors). (a) Chứng tỏ rằng độ rọi năng lượng trung bình, theo nhiều điểm, bằng $N$ lần độ rọi năng lượng của một sóng. Dùng trung bình của cosin từ @exr:coh-mean-cos-proof. (b) Với $N$ lớn, phần các điểm có độ rọi năng lượng lớn hơn $I$ là $e^{-I/\bar I}$, như ở @fig:coh-speckle. Tìm phần các điểm tối hơn mức trung bình, và phần các điểm sáng hơn ba lần mức trung bình. (c) Độ rọi năng lượng có khả năng xảy ra nhất tại một điểm là bao nhiêu?

::: figure fig:coh-exr-phasors {fig=e3-08-exr-phasors width=0.75}
Tổng mô phỏng của 40 phasor cùng độ dài với các pha ngẫu nhiên, nối đầu với đuôi, không phải dữ liệu đo. (a) Tổng của chúng tại một điểm của hạt sáng. (b) Tổng của chúng tại một điểm của hạt tối, nơi chúng gần như quay về điểm xuất phát.
:::
:::

::: exercise exr:coh-projector {level=3 kind=context}
Máy chiếu laser chiếu một hình mà đốm sáng làm các phần trắng lấm tấm hạt. Hãy đo độ lấm tấm bằng độ tương phản $C$, tức độ trải của độ rọi năng lượng chia cho giá trị trung bình. Đốm sáng phát triển đầy đủ, theo quy luật $e^{-I/\bar I}$, có $C = 1$. (a) Màn rung, hoặc tấm khuếch tán chuyển động, cho $M$ hình đốm sáng độc lập trong thời gian của một lần nhìn. Độ rọi năng lượng của chúng cộng lại. Giải thích vì sao độ tương phản giảm còn $C = 1/\sqrt{M}$. (b) Mắt nhận ra đốm sáng khi độ tương phản còn khoảng 0,05. Tìm $M$. (c) Máy chiếu dùng ba laser, đỏ, lục và lam, mỗi laser có vài vạch. Vì sao phổ rộng hơn cũng có ích, và vì sao màn được cố ý làm nhám?
:::

## Bài thực hành

::: exercise exr:coh-lab-fit {level=2 kind=computation}
Lấy logarit của @eq:coh-lab-gauss: $\ln(\mathcal{V}_0/\mathcal{V})$ tăng theo $x^2$. (a) Dùng đỉnh của @tbl:coh-lab-led làm $\mathcal{V}_0 = 0{,}91$, và trung bình của hai số đọc ở $m = \pm\qty{4}{\micro m}$. Tìm $\Delta\sigma$ và $\Delta\lambda$ ở \qty{630}{nm}. (b) Làm lại với các số đọc ở $m = \pm\qty{6}{\micro m}$. (c) Các số đọc ở $\pm\qty{10}{\micro m}$ là 0,03 và 0,01. Vì sao chúng ít có ích ở đây?
:::

::: exercise exr:coh-lab-modes {level=3 kind=context}
Điốt của bút laser là hốc cộng hưởng có độ dài $L = \qty{0.50}{mm}$ và chiết suất $n = 3{,}5$. Nó có thể chạy trên mọi tần số mà một số nguyên nửa bước sóng vừa khít trong hốc (@fig:coh-exr-modes). (a) Chứng tỏ rằng các mode này cách nhau $c/(2nL)$ theo tần số. Tìm khoảng cách đó theo GHz, và theo nanômét ở \qty{650}{nm}. (b) Bài thực hành tìm được bề rộng \qty{0.35}{nm}. Khoảng bao nhiêu mode chạy cùng lúc? (c) Mỗi mode tạo ra vân riêng, và độ rọi năng lượng của chúng cộng lại. Chứng tỏ rằng mọi vân trở lại cùng nhịp khi hiệu đường đi đạt $2nL$. Tìm độ dịch của gương mà ở đó bài thực hành sẽ thấy các vân trở lại.

::: figure fig:coh-exr-modes {fig=e3-08-exr-modes width=0.75}
Mô hình bút laser có vài mode, không phải dữ liệu đo. (a) Phổ: các vạch cách nhau \qty{0.12}{nm} dưới đường bao dạng Gauss rộng \qty{0.35}{nm}. (b) Độ rõ của vân theo hiệu đường đi $x$: nó giảm như ở @tbl:coh-lab-laser, và trở lại ở $x = 2nL$.
:::
:::
