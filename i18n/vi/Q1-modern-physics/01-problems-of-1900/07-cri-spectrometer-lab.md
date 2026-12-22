---
title: "Thí nghiệm: một máy quang phổ bằng điện thoại"
source: content/Q1-modern-physics/01-problems-of-1900/07-cri-spectrometer-lab.md
source_hash: "da66e75b"
translator: agent
reviewed_by: ""
---

Các vạch của @fig:cri-spectra là bằng chứng của @sec:cri-atoms. Trong thí nghiệm này bạn làm một dụng cụ cho thấy các vạch đó: một cái hộp, một khe bằng bìa đen và một mảnh đĩa DVD đặt trước camera của một điện thoại. Bạn hiệu chuẩn nó bằng các vạch của thuỷ ngân trong một đèn huỳnh quang, mà NIST cho bước sóng đến $\qty{0.0001}{nm}$, rồi đo ánh sáng của một đèn LED trắng và của một dây tóc nóng. Các chương 3, 4, 8 và 13 dùng lại máy quang phổ này.

## Đĩa DVD làm cách tử

Mặt ghi dữ liệu của một đĩa DVD có một rãnh xoắn ốc gồm các hố nhỏ. Các vòng của đường xoắn cách nhau $d = \qty{0.74}{\micro m}$, nên một mảnh DVD có $1/d = 1351$ vạch trên một milimét. Trên một mảnh rộng $\qty{2}{cm}$, các vòng gần như thẳng và song song, và mảnh đĩa hoạt động như một cách tử. Ánh sáng chiếu vuông góc vào một cách tử đi ra theo các hướng mà ở đó sóng từ hai vạch kề nhau lệch nhau về đường đi một số nguyên lần bước sóng (@sec:itf-many-sources, @eq:itf-far-angles):

$$ d\sin\theta = n\lambda, \qquad n = 0, 1, 2, \ldots $$ {#eq:cri-grating}

Ở đây $\theta$ là góc so với pháp tuyến của cách tử và $n$ là bậc. Với bậc một của đĩa DVD, vạch tím của thuỷ ngân ở $\qty{404.66}{nm}$ đi ra ở $\theta = \qty{33.15}{°}$, vạch lục ở $\qty{546.08}{nm}$ ở $\qty{47.56}{°}$ và ánh sáng đỏ sẫm ở $\qty{700}{nm}$ ở $\qty{71.08}{°}$. Bậc hai cần $2\lambda < d$, tức là $\lambda < \qty{370}{nm}$, nên không có ánh sáng nhìn thấy nào có bậc hai, và các bậc không thể chồng lên nhau. @eq:cri-grating đúng khi ánh sáng tới vuông góc với cách tử và các vạch cách đều nhau; khe và hộp bảo đảm điều kiện thứ nhất.

Camera biến mỗi hướng $\theta$ thành một vị trí $X$ trên ảnh, đếm bằng điểm ảnh. Quan hệ giữa $X$ và $\lambda$ phụ thuộc vào thấu kính, vào góc mà bạn đặt điện thoại và vào kích thước của các điểm ảnh, và bạn không biết rõ các yếu tố này. Vì vậy bạn không tính quan hệ đó: bạn đo nó trên các vạch đã biết bước sóng. Bước này là phép hiệu chuẩn máy quang phổ. Trong khoảng của các vạch thuỷ ngân, một hàm bậc hai là đủ:

$$ \lambda = b_0 + b_1(X - X_\mathrm{c}) + b_2(X - X_\mathrm{c})^2 . $$ {#eq:cri-calibration}

Tâm $X_\mathrm{c}$ là một số tròn gần giữa các vạch, để phép tính gọn hơn. Một phép khớp @eq:cri-calibration với năm vạch có $5 - 3 = 2$ bậc tự do, và các phần dư của nó cho biết nó tốt đến đâu. Nó chỉ có giá trị giữa vạch đầu và vạch cuối của phép hiệu chuẩn. Ra ngoài khoảng đó nó ngoại suy, và sai số tăng nhanh.

::: example ex:cri-three-lines (Hiệu chuẩn từ ba vạch)
Ba vạch mạnh nhất của thuỷ ngân, ở $\qty{404.66}{nm}$, $\qty{435.83}{nm}$ và $\qty{546.08}{nm}$, nằm ở $X = 1120$, $1282$ và $1876\ \mathrm{px}$ trên ảnh mô phỏng của bản ghi mẫu dưới đây. Hãy tìm hàm bậc hai @eq:cri-calibration đi qua chúng, với $X_\mathrm{c} = 1600\ \mathrm{px}$, và dùng nó để dự đoán hai vạch vàng ở $X = 2063$ và $2074\ \mathrm{px}$. Bước sóng thật của chúng là $\qty{576.96}{nm}$ và $\qty{579.07}{nm}$.

*Lời giải.* Với $x = X - X_\mathrm{c}$, ba vạch cho $x = -480$, $-318$ và $276\ \mathrm{px}$, và ba phương trình tuyến tính cho $b_0$, $b_1$ và $b_2$. Nghiệm của chúng là $b_0 = \qty{495.648}{nm}$, $b_1 = 0{,}185211\ \mathrm{nm/px}$ và $b_2 = -9{,}073 \times 10^{-6}\ \mathrm{nm/px^2}$. Tại $x = 463$ và $474\ \mathrm{px}$, hàm bậc hai cho $\qty{579.46}{nm}$ và $\qty{581.40}{nm}$, dài hơn $\qty{2.49}{nm}$ và $\qty{2.33}{nm}$. Một hàm bậc hai qua ba điểm khớp đúng với chúng, nên ba vạch không cho phép kiểm tra phép hiệu chuẩn. Trong sai số này, khoảng $\qty{1.8}{nm}$ đến từ hình dạng: hàm bậc hai không phải là đường cong đúng của @eq:cri-grating và camera. Phần còn lại đến từ sai số đọc của ba vạch. Với cả năm vạch trong một phép khớp bình phương tối thiểu, các phần dư trong thí nghiệm dưới đây nhỏ hơn $\qty{0.6}{nm}$.
:::

## Thí nghiệm

::: lab lab:cri-phone-spectrometer (Một máy quang phổ bằng điện thoại) {kind=home kit=phone}
*Mục tiêu.* Làm một máy quang phổ từ một điện thoại và một mảnh đĩa DVD, hiệu chuẩn nó trên năm vạch của thuỷ ngân, rồi đo đỉnh của một đèn LED trắng và khoảng bước sóng của một bóng đèn sợi đốt.

*Dụng cụ.* Một điện thoại. Một đĩa DVD ghi được (DVD-R) mà bạn không còn cần. Một cái hộp dài khoảng $\qty{15}{cm}$ đến $\qty{20}{cm}$, như một hộp giày hoặc một hộp trà. Bìa đen, một dao rọc giấy, kéo và băng dính. Một đèn huỳnh quang compact hoặc một bóng đèn tuýp huỳnh quang trong máng đèn của nó. Một đèn LED trắng và, nếu tìm được, một bóng đèn sợi đốt. Một ứng dụng quang phổ miễn phí, hoặc bất kì chương trình nào cho thấy vị trí của một điểm ảnh trên ảnh.

*Lắp đặt.* @fig:cri-lab-box cho thấy cái hộp.

1. Cắt một hình vuông khoảng $\qty{2}{cm}$ từ đĩa DVD-R, gần mép ngoài. Ấn lưỡi dao vào mép cắt và tách hai lớp nhựa. Trên một lớp có một màng mỏng chất nhuộm hoặc kim loại: hãy bóc nó ra bằng băng dính. Lớp nhựa trong còn lại là cách tử.
2. Khoét một lỗ khoảng $\qty{1}{cm}$ ở một đầu hộp. Dán hai miếng bìa đen lên lỗ, với hai mép cắt thẳng cách nhau khoảng $\qty{0.3}{mm}$, bằng độ dày của ba tờ giấy. Đó là khe.
3. Ở đầu kia, khoét một lỗ cho camera và dán cách tử lên đó, với các rãnh song song với khe. Các rãnh chạy theo các vòng tròn của đĩa.
4. Gấp một cái nêm bằng bìa để giữ điện thoại với camera áp vào cách tử, quay khoảng $\qty{50}{°}$ so với trục của hộp, sao cho bậc một của khe nằm ngang giữa ảnh. Đóng hộp lại để chỉ có ánh sáng của khe đi vào.
5. Trong ứng dụng camera, hãy tắt đèn flash và chế độ dải tương phản động rộng (HDR), và khoá lấy nét và độ phơi sáng nếu ứng dụng cho phép.

::: figure fig:cri-lab-box {fig=q1-01-lab-box width=0.8}
Máy quang phổ nhìn từ trên xuống, với nắp mở. Ánh sáng từ đèn đi vào qua khe (bên trái) và tới mảnh DVD theo phương vuông góc (bên phải). Bậc một đi ra ở $\theta$ từ $\qty{33}{°}$ với ánh sáng tím đến $\qty{71}{°}$ với ánh sáng đỏ, @eq:cri-grating. Điện thoại đặt trên một cái nêm với camera quay $\qty{50}{°}$, để cả chùm tia rơi vào ảnh.
:::

*Các bước.*

1. Đặt khe cách đèn huỳnh quang khoảng $\qty{0.5}{m}$ và chụp một ảnh. Bạn thấy một dải màu với các vạch sáng: một vạch tím (mờ), một vạch lam, một vạch lục sáng và hai vạch vàng sát nhau, @fig:cri-lab-lamp. Đó là các vạch thuỷ ngân ở $\qty{404.66}{nm}$, $\qty{435.83}{nm}$, $\qty{546.08}{nm}$, $\qty{576.96}{nm}$ và $\qty{579.07}{nm}$ trong không khí [@kramida2026]. Các màu rộng giữa chúng đến từ lớp bột huỳnh quang trên thành ống.
2. Đọc vị trí $X$ của tâm mỗi vạch, bằng điểm ảnh, dọc theo một hàng của ảnh đi qua giữa dải màu.
3. Không dịch điện thoại trong hộp, chụp ảnh đèn LED trắng và bóng đèn sợi đốt.
4. Đọc vị trí của đỉnh lam của đèn LED và của đỉnh dải vàng rộng của nó. Với bóng đèn sợi đốt, đọc hai đầu của dải, nơi độ sáng giảm còn khoảng một phần mười độ sáng lớn nhất.

::: figure fig:cri-lab-lamp {fig=q1-01-lab-lamp width=1}
Một ảnh mô phỏng của đèn huỳnh quang qua máy quang phổ, không phải một phép đo: độ sáng dọc theo một hàng theo vị trí điểm ảnh $X$, từ mô hình của bản ghi mẫu. Năm vạch thuỷ ngân dùng để hiệu chuẩn được ghi kèm bước sóng NIST của chúng. Các đỉnh không ghi đến từ lớp bột huỳnh quang; đỉnh đỏ cao gần $2290\ \mathrm{px}$ là của europi ở khoảng $\qty{612}{nm}$, và đỉnh lục của terbi gần $\qty{543}{nm}$ nằm cách vạch lục của thuỷ ngân $15\ \mathrm{px}$ về bên trái.
:::

*Phân tích.*

1. Khớp @eq:cri-calibration với năm cặp $(X, \lambda)$ bằng phương pháp bình phương tối thiểu, với một bảng tính hoặc với phyphox [@staacks2018]. Vẽ các phần dư, tức $\lambda$ trừ giá trị khớp, theo $X$. Chúng phải trông ngẫu nhiên và nhỏ hơn khoảng $\qty{1}{nm}$.
2. Tìm độ lệch chuẩn của các phần dư, $s^2 = \sum r_i^2/(5 - 3)$, và ma trận hiệp phương sai của các hệ số, $\mathbf{C} = s^2(\mathbf{A}^\mathsf{T}\mathbf{A})^{-1}$, trong đó các hàng của $\mathbf{A}$ là $(1, x_i, x_i^2)$ với $x_i = X_i - X_\mathrm{c}$. Một bảng tính cho cả hai.
3. Với một số đọc mới $X$, tính $\lambda$ từ @eq:cri-calibration. Độ bất định của nó có hai phần. Phép khớp cho $\sigma_\mathrm{fit}^2 = \mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ với $\mathbf{J} = (1, x, x^2)$. Các hệ số tương quan với nhau, nên các số hạng ngoài đường chéo của $\mathbf{C}$ phải giữ trong tổng. Sai số đọc $\sigma_X$ của vạch mới thêm $(\mathrm{d}\lambda/\mathrm{d}X)\,\sigma_X$, với $\mathrm{d}\lambda/\mathrm{d}X = b_1 + 2b_2x$. Hai phần độc lập với nhau, nên chúng cộng theo căn của tổng bình phương.
4. Tìm độ phân giải: bề rộng của một vạch ở nửa chiều cao của nó, bằng điểm ảnh, nhân với $\mathrm{d}\lambda/\mathrm{d}X$. Kiểm tra xem hai vạch vàng, cách nhau $\qty{2.11}{nm}$, có tách rời nhau không.

*Một bản ghi mẫu.* Các số đọc trong bảng là số mô phỏng. Chúng đến từ một mô hình gồm một cách tử DVD $\qty{740}{nm}$ đặt trước một camera quay $\qty{50}{°}$, với một sai số đọc $1{,}5\ \mathrm{px}$ thêm ngẫu nhiên vào mỗi vạch, và chúng không phải là một phép đo. Hãy tự chụp ảnh và dùng số của chính bạn; số của bạn sẽ khác, vì điện thoại và hộp của bạn khác.

| Ánh sáng | Vạch | $X$ (px) |
| --- | --- | --- |
| thuỷ ngân | $\qty{404.66}{nm}$ | 1120 |
| thuỷ ngân | $\qty{435.83}{nm}$ | 1282 |
| thuỷ ngân | $\qty{546.08}{nm}$ | 1876 |
| thuỷ ngân | $\qty{576.96}{nm}$ | 2063 |
| thuỷ ngân | $\qty{579.07}{nm}$ | 2074 |
| LED trắng | đỉnh lam | 1364 |
| LED trắng | đỉnh của dải vàng | 1957 |
| bóng sợi đốt | đầu lam, một phần mười độ sáng lớn nhất | 1214 |
| bóng sợi đốt | đầu đỏ, một phần mười độ sáng lớn nhất | 2846 |

Phép khớp với $X_\mathrm{c} = 1600\ \mathrm{px}$ cho $b_0 = \qty{496.48(74)}{nm}$, $b_1 = (0{,}18308 \pm 0{,}00068)\ \mathrm{nm/px}$ và $b_2 = (-1{,}86 \pm 0{,}41) \times 10^{-5}\ \mathrm{nm/px^2}$, @fig:cri-lab-calibration. Các phần dư là $+0{,}35$, $-0{,}54$, $+0{,}48$, $-0{,}29$ và $\qty{-0.01}{nm}$, nên $s = \qty{0.61}{nm}$. Riêng sai số đọc $1{,}5\ \mathrm{px}$ cho khoảng $\qty{0.3}{nm}$; phần còn lại của $s$ đến từ hình dạng của hàm bậc hai. Hệ số tương quan của $b_0$ và $b_2$ là $-0{,}93$: một phép khớp có độ cong lớn hơn cần một giá trị nhỏ hơn ở tâm.

Với đỉnh lam của đèn LED, $x = -236\ \mathrm{px}$, và @eq:cri-calibration cho $\lambda = \qty{452.23}{nm}$. Tổng $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ có ba số hạng trên đường chéo, $0{,}549 + 0{,}025 + \qty{0.052}{nm^2}$, và ba số hạng ngoài đường chéo, $-0{,}005 - 0{,}314 + \qty{0.007}{nm^2}$, nên $\sigma_\mathrm{fit}^2 = \qty{0.316}{nm^2}$ và $\sigma_\mathrm{fit} = \qty{0.56}{nm}$. Nếu bỏ các số hạng ngoài đường chéo, kết quả sẽ là $\qty{0.79}{nm}$, lớn hơn 40 phần trăm. Độ dốc là $\mathrm{d}\lambda/\mathrm{d}X = 0{,}1919\ \mathrm{nm/px}$; đỉnh lam đủ nhọn để đọc đến $1{,}5\ \mathrm{px}$, như với các vạch, nên sai số đọc thêm $\qty{0.29}{nm}$, và
$$ \lambda_\mathrm{LED} = \qty{452.23}{nm} \pm \sqrt{\qty{0.316}{nm^2} + (\qty{0.29}{nm})^2} = \qty{452.2(6)}{nm} . $$
Dải vàng của đèn LED rộng, và đỉnh của nó bất định khoảng $10\ \mathrm{px}$. Nó cho $\qty{559.5(17)}{nm}$. Đầu lam của bóng sợi đốt, đọc đến $15\ \mathrm{px}$, ở $\qty{423(3)}{nm}$. @fig:cri-lab-spectra cho thấy cả hai phổ.

Đầu đỏ của bóng sợi đốt ở $X = 2846\ \mathrm{px}$, xa hơn vạch cuối của phép hiệu chuẩn $772\ \mathrm{px}$. Phép khớp cho $\qty{695.7}{nm}$ ở đó, nhưng đây là một phép ngoại suy, và sai số hình dạng của hàm bậc hai tăng nhanh ra ngoài các vạch. @eq:cri-grating với các góc của camera cho $\qty{677.5}{nm}$ (@exr:cri-lab-extrapolate). Hãy ghi đầu đỏ là "xa hơn $\qty{600}{nm}$" cho đến khi bạn có một vạch hiệu chuẩn ở vùng đỏ.

Vạch lục rộng khoảng $6\ \mathrm{px}$ ở nửa chiều cao. Ở $\qty{546}{nm}$, độ dốc là $0{,}172\ \mathrm{nm/px}$, nên độ phân giải khoảng $\qty{1.0}{nm}$. Hai vạch vàng cách nhau $11\ \mathrm{px}$ trong bản ghi, $13\ \mathrm{px}$ trong mô hình, và chúng tách rời nhau.

::: figure fig:cri-lab-calibration {fig=q1-01-lab-calibration width=1 interactive=spectrometer-calibrate}
Phép hiệu chuẩn của bản ghi mẫu, từ các số đọc mô phỏng, không phải một phép đo. (a) Năm vạch thuỷ ngân (chấm) và phép khớp bậc hai @eq:cri-calibration (nét liền giữa các vạch, nét đứt ra ngoài chúng), cùng với phương trình cách tử @eq:cri-grating cho camera của mô hình (nét mảnh). Giữa các vạch hai đường cong khớp nhau tốt hơn $\qty{0.6}{nm}$; ở đầu đỏ của bóng sợi đốt, $X = 2846\ \mathrm{px}$, hàm bậc hai dài hơn $\qty{18}{nm}$. (b) Các phần dư, với dải $\pm s = \pm\qty{0.61}{nm}$.
:::

::: figure fig:cri-lab-spectra {fig=q1-01-lab-spectra width=0.8}
Các phổ mô phỏng, không phải phép đo: một đèn LED trắng (màu nhấn) và một bóng sợi đốt ở $\qty{2800}{K}$ (màu mực), như một mô hình camera điện thoại thấy chúng, mỗi phổ chia cho cực đại của chính nó. Chip lam của đèn LED cho đỉnh hẹp ở $\qty{452}{nm}$, và lớp bột huỳnh quang cho dải rộng. Sự giảm của bóng sợi đốt trên $\qty{650}{nm}$ đến từ kính lọc của camera, không đến từ bóng đèn. Vùng xa hơn vạch thuỷ ngân cuối cùng, $\qty{579}{nm}$, nằm ngoài phép hiệu chuẩn (tô đậm).
:::

*Những điểm cần nghi ngờ.* Số đọc của một vạch phụ thuộc vào hàng của ảnh mà bạn chọn, vì ảnh của khe có thể nghiêng. Hãy dùng cùng một hàng cho mọi vạch và mọi nguồn sáng. Camera thêm độ nhạy riêng của nó vào mọi phổ: đỉnh của một vạch hẹp không dịch, nhưng đỉnh của một dải rộng dịch về phía các màu mà camera thấy rõ nhất, và đầu đỏ của bóng sợi đốt là giới hạn của camera, không phải của bóng đèn. Chương 3 cần hình dạng thật và hiệu chỉnh điều này. Với một đèn có ba loại bột huỳnh quang, vạch lục của thuỷ ngân nằm trên sườn của một vạch terbi gần $\qty{543}{nm}$: hãy lấy đỉnh nhọn của vạch lục, không lấy giữa dải lục. Nếu điện thoại dịch trong hộp giữa hai lần chụp, phép hiệu chuẩn không còn đúng; hãy kiểm tra bằng một ảnh thứ hai của đèn huỳnh quang ở cuối.

*Bản ghi của bạn.* Lập cùng một bảng với số đọc của bạn và cùng một phép khớp. Hãy thử ánh sáng Mặt Trời phản xạ từ một tờ giấy trắng: các vạch tối của Mặt Trời hiện ra trong phổ, như vạch hiđrô ở $\qty{486}{nm}$ và các vạch magie gần $\qty{517}{nm}$. Hãy tìm bước sóng của chúng bằng phép hiệu chuẩn của bạn, và so sánh vạch hiđrô với giá trị mà Chương 8 cho. Các vạch natri gần $\qty{589}{nm}$ nằm xa hơn vạch cuối của phép hiệu chuẩn, nên bước sóng của chúng từ phép khớp chỉ là một ước lượng.

::: safety
Không bao giờ nhìn vào Mặt Trời, dù qua hộp hay không, và không bao giờ hướng camera vào Mặt Trời. Với ánh sáng Mặt Trời, chỉ dùng ánh sáng từ giấy trắng dưới nắng. Cắt đĩa DVD và bìa trên một tấm kê, hướng lưỡi dao ra xa tay, và cẩn thận với các mép sắc của các mảnh đĩa. Chỉ dùng đèn huỳnh quang trong máng đèn của nó; nếu một bóng đèn vỡ, hãy mở cửa sổ, ra khỏi phòng 15 phút và gom các mảnh bằng bìa cứng và băng dính, không dùng máy hút bụi, vì bóng đèn chứa một lượng nhỏ thuỷ ngân. Bóng đèn sợi đốt rất nóng: đừng chạm vào nó khi đèn đang bật.
:::
:::

Máy quang phổ của thí nghiệm này không phải là một dụng cụ chính xác, nhưng nó làm được điều mà các máy quang phổ năm 1900 đã làm: nó cho thấy một vật rắn nóng cho một dải liên tục và một chất khí gồm các nguyên tử cho các vạch. Kirchhoff và Bunsen tìm ra nguyên tố xêsi năm 1860 và rubiđi năm 1861 bằng một dụng cụ gồm một lăng kính và vài thấu kính. Với phép hiệu chuẩn của bạn, bạn có thể đo bước sóng của một vạch đến khoảng một nanômét.
