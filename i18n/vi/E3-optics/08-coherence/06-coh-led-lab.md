---
title: "Thực hành: độ dài kết hợp của LED"
source: content/E3-optics/08-coherence/06-coh-led-lab.md
source_hash: "a2d828f9"
translator: agent
reviewed_by: ""
---

Hai nhánh của giao thoa kế Michelson có thể lệch nhau bao nhiêu trước khi các vân của LED mờ đi? Bài thực hành này đo khoảng cách đó với LED đỏ và với bút laser. Từ đó nó tìm bề rộng phổ của mỗi nguồn. Bài dùng giao thoa kế Michelson của bài thực hành trên bàn bếp ở Chương 7 (@sec:ifr-michelson-lab). Các bảng của mục này là số đọc mô phỏng, không phải phép đo, và @fig:coh-lab-setup cho thấy cách bố trí.

::: figure fig:coh-lab-setup {fig=e3-08-lab-setup width=1}
Cách bố trí nhìn từ trên xuống, không theo tỉ lệ. LED chiếu qua lỗ kim trên giấy bạc và thấu kính tiêu cự ngắn tới bản chia chùm BS. Bút laser có thể thay chỗ cho LED. Gương M2 dịch chuyển nhờ vít của bộ dụng cụ. Điện thoại có cảm biến ánh sáng ở tâm các vân trên tấm bìa đọc độ rọi năng lượng.
:::

## Mô hình

Độ rõ của vân theo hiệu đường đi $x$ là độ kết hợp $\lvert\gamma\rvert$ của ánh sáng (@eq:coh-visibility). Nó được nhân với thừa số $\mathcal{V}_0$ nhỏ hơn 1, do hai chùm không bằng nhau và gương không hoàn hảo. Khi gương dịch $m$ khỏi chỗ hai đường đi bằng nhau, $x = 2m$. Phổ của LED gần với dạng Gauss có bề rộng $\Delta\lambda$ ở nửa chiều cao, nên
$$ \mathcal{V} = \mathcal{V}_0 \exp\!\left[-\frac{(\pi\,\Delta\sigma\,x)^2}{4\ln 2}\right] , \qquad \Delta\sigma = \frac{\Delta\lambda}{\lambda^2} . $$ {#eq:coh-lab-gauss}
Độ rõ của vân giảm còn một nửa giá trị đỉnh khi số mũ bằng $-\ln 2$, tức là ở hiệu đường đi $x_{1/2} = 2\ln 2/(\pi\Delta\sigma) = 0{,}441/\Delta\sigma$. Độ dài kết hợp của phổ dạng Gauss là $\ell_\mathrm{c} = 0{,}664/\Delta\sigma$ (@tbl:coh-tau-c), nên
$$ \ell_\mathrm{c} = 1.51\,x_{1/2} , \qquad \Delta\lambda = \frac{0.441\,\lambda^2}{x_{1/2}} . $$ {#eq:coh-lab-width}
LED đỏ có $\Delta\lambda = \qty{20}{nm}$ ở \qty{630}{nm} cho $x_{1/2} = \qty{8.8}{\micro m}$. Các vân chỉ rõ khi gương cách chỗ hai đường đi bằng nhau trong khoảng \qty{4}{\micro m}, tức vài vạch chia của vít.

LED là nguồn rộng: nhìn gần, nó là con chip rộng khoảng \qty{0.3}{mm}. Vì vậy lỗ kim cũng quan trọng. Nó thu hẹp góc của nguồn, và các vân trên tấm bìa trở nên đủ rộng cho cảm biến (@sec:coh-spatial).

::: lab lab:coh-led-coherence (Độ dài kết hợp của LED) {kind=home kit=optics}
*Mục tiêu.* Đo độ rõ của vân theo vị trí của gương, với LED đỏ và với bút laser. Tìm độ dài kết hợp của mỗi nguồn, và bề rộng phổ của mỗi nguồn từ @eq:coh-lab-width.

*Dụng cụ.* Bộ giao thoa kế Michelson của Chương 7, có vít dịch M2 \qty{1}{\micro m} cho mỗi vạch chia. LED đỏ 5 mm loại vỏ trong, sáng mạnh, kèm bảng thông số (đỉnh \qty{630}{nm}, bề rộng \qty{20}{nm}), và LED trắng cũng loại vỏ trong, sáng mạnh. Cần LED sáng vì cảm biến của điện thoại phải đọc được các vân sau lỗ kim \qty{0.5}{mm}. Đế pin cho ba pin AA, tức \qty{4.5}{V}, và điện trở \qty{150}{\ohm}. Dòng qua LED trắng khoảng \qty{10}{mA}, qua LED đỏ khoảng \qty{17}{mA}. Bút laser đỏ loại 2, công suất dưới 1 mW. Giấy bạc nhà bếp và đinh ghim. Thấu kính tiêu cự ngắn 25 tới \qty{50}{mm}, tốt nhất là loại \qty{25}{mm}. Tấm bìa trắng và băng dính. Điện thoại có ứng dụng miễn phí phyphox. Phòng tối.

*Các bước.*

1. Chỉnh giao thoa kế Michelson bằng laser như ở Chương 7, cho tới khi các vân tròn hiện ra trên tấm bìa. Dùng thước làm hai nhánh bằng nhau trong phạm vi khoảng một milimét.
2. Vặn vít của M2 theo chiều làm các vân tròn co vào tâm và rộng ra. Dừng lại khi chỉ còn một hoặc hai vân tròn phủ kín tấm bìa. Khi đó hai nhánh bằng nhau trong phạm vi khoảng \qty{0.1}{mm}.
3. Dùng đinh ghim chọc lỗ rộng khoảng \qty{0.5}{mm} trên giấy bạc. Dán lỗ này trước LED đỏ, đặt thấu kính phía sau sao cho lỗ kim nằm ở tiêu điểm, rồi đặt cả cụm vào chỗ của laser. Vặn vít chậm, mỗi lần một vạch chia, và quan sát tấm bìa. Các vân đỏ hiện ra khi gương cách chỗ hai đường đi bằng nhau trong khoảng \qty{10}{\micro m}.
4. Đặt LED trắng, vẫn với lỗ kim đó, vào chỗ LED đỏ. Vặn vít chậm cho tới khi vài vân màu có tâm trắng hiện ra. Đó là vân ánh sáng trắng của @sec:coh-temporal. Dừng lại ở tâm trắng. Đây là chỗ hai đường đi bằng nhau, $m = 0$.
5. Đặt lại LED đỏ. Dán điện thoại sao cho cảm biến ánh sáng ở tâm các vân, và mở phép đo *Light* của phyphox.
6. Tắt LED và đọc cảm biến. Đây là số đọc tối của căn phòng; hãy trừ nó khỏi mọi số đọc.
7. Vặn vít lùi về dưới $m = \qty{-10}{\micro m}$. Từ đó chỉ vặn theo một chiều. Khi đó độ rơ của vít, tức đoạn vặn không mà gương chưa dịch, luôn được khử. Lấy các vị trí từ $-10$ tới $\qty{10}{\micro m}$, cách nhau 2 vạch chia. Ở mỗi vị trí, đọc độ rọi năng lượng lớn nhất và nhỏ nhất trong khi vít đi tiếp thêm một vạch chia. Lần dịch đó ứng với \qty{2}{\micro m} hiệu đường đi, khoảng 3 vân, và $m$ là điểm giữa của nó. Rồi tìm $\mathcal{V} = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$.
8. Đặt laser vào chỗ LED. Chùm tia rộng khoảng \qty{0.8}{mm} và giữ nhịp trên toàn bề ngang (@sec:coh-speckle), nên không cần lỗ kim. Vặn vít lùi về dưới $m = 0$, rồi lặp lại bước 7 theo từng bước \qty{0.1}{mm}, tới \qty{0.6}{mm}.

::: safety
Laser là bút đỏ loại 2, dưới 1 mW. Không bao giờ nhìn vào chùm tia, hay ảnh phản xạ trong gương và bản chia chùm; chỉ nhìn vào tấm bìa. Giữ chùm tia thấp hơn tầm mắt, và không bao giờ chiếu vào người hay vật nuôi. Không nhìn lâu vào LED sáng từ khoảng cách gần. Hãy dùng điện trở với LED, nếu không LED và pin sẽ nóng lên. Đinh ghim và mép giấy bạc sắc.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của @tbl:coh-lab-led và @tbl:coh-lab-laser là số đọc mô phỏng, không phải phép đo. Chúng được tạo từ @eq:coh-lab-gauss với $\mathcal{V}_0 = 0{,}90$ và sai số khoảng 0,02. LED là LED của bảng thông số, còn laser có bước sóng \qty{650}{nm} và $\ell_\mathrm{c} = \qty{0.8}{mm}$. Hãy tự đo và dùng số của chính bạn.

| $m$ (µm) | $-10$ | $-8$ | $-6$ | $-4$ | $-2$ | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{V}$ | 0,03 | 0,13 | 0,26 | 0,52 | 0,79 | 0,91 | 0,79 | 0,50 | 0,23 | 0,08 | 0,01 |

: Độ rõ mô phỏng của các vân của LED đỏ theo độ dịch $m$ của gương khỏi chỗ hai đường đi bằng nhau. {#tbl:coh-lab-led}

Đỉnh của @tbl:coh-lab-led là 0,91, nên một nửa là 0,455. Ở bên phải, độ rõ của vân đi qua 0,455 giữa 4 và \qty{6}{\micro m}. Đường thẳng nối hai số đọc đặt điểm này ở $m = \qty{4.33}{\micro m}$. Ở bên trái, cách làm tương tự cho $m = \qty{-4.50}{\micro m}$. Vậy nửa bề rộng theo $m$ là \qty{4.42}{\micro m}, và theo đường đi là $x_{1/2} = \qty{8.83}{\micro m}$ (@fig:coh-lab-visibility (a)). Khi đó @eq:coh-lab-width cho
$$ \ell_\mathrm{c} = 1.51 \times \qty{8.83}{\micro m} = \qty{13.3}{\micro m} , \qquad \Delta\lambda = \frac{0.441 \times (\qty{630e-9}{m})^2}{\qty{8.83e-6}{m}} = \qty{19.8}{nm} , $$
so với \qty{20}{nm} trên bảng thông số. Con số \qty{20}{\micro m} của LED đỏ trong @tbl:coh-sources đến từ công thức phổ phẳng $\lambda^2/\Delta\lambda$, ở đây cho \qty{19.8}{\micro m}. Thừa số Gauss 0,664 đưa nó về \qty{13.2}{\micro m}, đúng như bài thực hành này tìm được.

| $m$ (mm) | 0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{V}$ | 0,91 | 0,83 | 0,63 | 0,38 | 0,19 | 0,09 | 0,03 |

: Độ rõ mô phỏng của các vân của bút laser theo độ dịch $m$ của gương khỏi chỗ hai đường đi bằng nhau. {#tbl:coh-lab-laser}

Các vân laser của @tbl:coh-lab-laser đi qua một nửa giá trị đỉnh ở $m = \qty{0.27}{mm}$. Vậy $x_{1/2} = \qty{0.54}{mm}$ và $\ell_\mathrm{c} = \qty{0.81}{mm}$. Bề rộng phổ của laser là $\Delta\lambda = 0{,}441 \times (\qty{650e-9}{m})^2/\qty{0.54e-3}{m} = \qty{0.35}{nm}$. Phổ này hẹp hơn phổ của LED sáu mươi lần, và quá hẹp cho máy quang phổ của Chương 12. Các vân đo được nó ở chỗ máy quang phổ không đo được.

::: figure fig:coh-lab-visibility {fig=e3-08-lab-visibility width=1}
Các số đọc mô phỏng của @tbl:coh-lab-led và @tbl:coh-lab-laser, không phải phép đo, cùng đường cong của @eq:coh-lab-gauss. (a) LED đỏ: độ rõ của vân theo độ dịch $m$ của gương, với nửa bề rộng \qty{4.42}{\micro m}. (b) Bút laser: cùng đồ thị trên thang dài hơn một trăm lần.
:::

*Độ bất định.* Mỗi độ rõ có sai số khoảng 0,02, do nhiễu của cảm biến và sự trôi của các vân. Đường thẳng nối hai số đọc cách nhau 2 vạch chia đặt điểm nửa đỉnh với sai số khoảng \qty{0.2}{\micro m}. Vít chỉ vặn theo một chiều, nên độ rơ không lọt vào các số đọc. Mỗi số đọc trải trên một vạch chia, và lấy $m$ ở điểm giữa lần dịch đó giữ sai số của $m$ dưới nửa vạch chia. Gộp lại chúng cho $\ell_\mathrm{c}$ với sai số khoảng 10 phần trăm. Khớp @eq:coh-lab-gauss với mọi số đọc cho kết quả tốt hơn hai điểm nửa đỉnh. Phổ của LED thật không phải dạng Gauss hoàn hảo. Hai cánh xa của phổ thêm một đuôi dài và yếu vào độ rõ của vân.

*Mở rộng.* Làm tương tự với LED trắng. Các vân chỉ kéo dài qua khoảng một micrômét độ dịch của gương, tức một vạch chia, nên với vít ta chỉ thấy được rằng độ dài kết hợp này ngắn. Kính lọc lục trước LED trắng làm các vân kéo dài hơn khoảng mười bốn lần. Điều này kiểm tra dự đoán ở đầu chương.
