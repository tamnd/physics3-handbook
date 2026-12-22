---
title: Thu ánh sáng
source: content/A1-astronomy/04-light-and-telescopes/03-tel-light-gathering.md
source_hash: "eae02ec1"
translator: agent:m1ch12
reviewed_by: ""
---

Phần lớn các ngôi sao gửi đến chúng ta quá ít ánh sáng để mắt có thể thấy. Vì thế kính thiên văn thu ánh sáng rơi trên một lỗ mở lớn và gom nó lại thành một ảnh nhỏ. Kính thiên văn được lợi bao nhiêu từ kích thước của lỗ mở, tính theo cấp sao của @sec:tel-magnitudes? Ta sẽ tìm ra, rồi theo ánh sáng qua các thấu kính và gương đến mặt phẳng tiêu, nơi một đầu thu ghi lại ánh sáng.

## Đồng tử của mắt

Mắt là dụng cụ đầu tiên để so sánh, nên ta bắt đầu với nó. Mắt thu ánh sáng qua đồng tử, cái lỗ tối ở giữa mống mắt. Trong ánh sáng mạnh, đồng tử của một người rộng khoảng $\qty{1.5}{mm}$, nhưng trong bóng tối nó mở đến khoảng $\qty{8}{mm}$ [@mcdougal2015], @fig:tel-pupil. Khi đó diện tích của nó tăng $(8/1{,}5)^2 = 28$ lần, nên mắt nhận vào gấp 28 lần phần ánh sáng rơi lên nó.

::: figure fig:tel-pupil {fig=a1-04-pupil width=0.9}
Đồng tử của mắt, theo tỉ lệ. (a) Trong ánh sáng mạnh nó rộng khoảng $\qty{1.5}{mm}$. (b) Trong bóng tối nó mở đến khoảng $\qty{8}{mm}$, với diện tích gấp 28 lần [@mcdougal2015]. Kích thước của mống mắt quanh nó chỉ là phác họa.
:::

Lỗ mở mà qua đó một dụng cụ thu ánh sáng là **khẩu độ** của nó. Với mắt, đó là đồng tử; với kính thiên văn, đó là thấu kính hay gương chính, và ta viết đường kính của nó là $D$. Nhưng đồng tử lớn nhất khác nhau ở mỗi người và nhỏ đi theo tuổi. Vì vậy chương này lấy $D = \qty{7}{mm}$ cho mắt trong bóng tối, một giá trị tròn hơi nhỏ hơn đồng tử lớn nhất.

## Diện tích thu và độ lợi

Một ngôi sao ở xa đến mức ánh sáng của nó đến như một thông lượng $F$, một công suất trên một đơn vị diện tích. Thông lượng này như nhau trên khắp lỗ mở (@sec:tel-flux-and-luminosity), nên lỗ mở càng lớn thì thu được càng nhiều. Một lỗ mở đường kính $D$ có diện tích $\pi D^2/4$, nên nó thu được công suất
$$ P = F\,\frac{\pi D^2}{4} . $$ {#eq:tel-collected-power}
Công suất tăng theo bình phương của đường kính, nên một kính thiên văn có đường kính gấp đôi thu được gấp bốn lần ánh sáng. Công suất mà một khẩu độ thu được từ một thông lượng cho trước là **khả năng thu ánh sáng** của nó, và người ta thường cho nó so với mắt đã thích nghi với bóng tối. Khẩu độ của một kính thiên văn 4 m thu được gấp 16 lần ánh sáng so với khẩu độ 1 m [@fraknoi2022, Section 6.1].

::: derivation der:tel-gain (Độ lợi tính theo cấp sao)
Xét một ngôi sao nhìn qua hai khẩu độ có đường kính $D_1$ và $D_2$. Cho toàn bộ ánh sáng mà mỗi khẩu độ thu được đến mắt hay đầu thu, với cùng một mức hao hụt ở cả hai. Theo @eq:tel-collected-power, các công suất thu được có tỉ số $P_1/P_2 = D_1^2/D_2^2$. Một ngôi sao cho công suất $P_1$ qua khẩu độ thứ nhất. Qua khẩu độ thứ hai, một ngôi sao cho cùng công suất ấy khi thông lượng của nó lớn hơn $D_1^2/D_2^2$ lần. Theo @eq:tel-magnitude-difference, một thông lượng lớn hơn theo hệ số này thì sáng hơn $2{,}5 \log_{10}(D_1^2/D_2^2)$ cấp sao. Vậy ngôi sao mờ nhất mà mỗi khẩu độ cho thấy chênh nhau
$$ \Delta m = 5 \log_{10} \frac{D_1}{D_2} . $$ {#eq:tel-gain}
Quy tắc này đúng cho một nguồn điểm, một ngôi sao, mà toàn bộ ánh sáng rơi vào ảnh của khẩu độ. Nhưng ánh sáng của một vật có kích thước, như một tinh vân, trải ra trên một ảnh lớn hơn. Vì vậy độ lợi về độ sáng trên một đơn vị diện tích của nó không như vậy.
:::

Mỗi hệ số 10 của đường kính thêm 5 cấp sao, và mỗi hệ số 2 thêm $5 \log_{10} 2 = 1{,}5$ cấp sao. @fig:tel-apertures vẽ các khẩu độ, từ mắt đến các kính thiên văn lớn nhất, theo tỉ lệ, cùng với độ lợi của mỗi cái so với mắt.

::: figure fig:tel-apertures {fig=a1-04-apertures width=1}
Các khẩu độ theo tỉ lệ, với độ lợi tính theo cấp sao của mỗi cái so với mắt đã thích nghi với bóng tối, $\qty{7}{mm}$, theo @eq:tel-gain. (a) Mắt, một vật kính của ống nhòm 10 × 50 ($\qty{50}{mm}$) và một kính thiên văn $\qty{20}{cm}$. (b) Hubble, $\qty{2.4}{m}$ [@nasa2026hubble]; JWST, $\qty{6.5}{m}$ [@stsci2026jwst]; một kính thiên văn Keck, $\qty{10}{m}$ [@keck2026]; và Kính thiên văn Cực lớn (ELT), $\qty{39}{m}$ [@eso2026]. JWST, Keck và ELT có gương ghép từ các mảnh lục giác, ở đây vẽ thành các vòng tròn có đường kính đã nêu.
:::

::: example ex:tel-binoculars (Ống nhòm so với mắt)
Ống nhòm ghi 10 × 50 phóng đại 10 lần và có các vật kính rộng $\qty{50}{mm}$. Nó được lợi bao nhiêu cấp sao so với mắt đã thích nghi với bóng tối, với $D_2 = \qty{7}{mm}$?

Xét một vật kính và một mắt. Với $D_1 = \qty{50}{mm}$, @eq:tel-gain cho
<!-- phb:allow N002 5 log10(50/7) = 4.27; the checker reads this log as the natural log -->
$$ \Delta m = 5 \log_{10} \frac{\qty{50}{mm}}{\qty{7}{mm}} = 5 \times 0.854 = 4.27 , $$
khoảng 4,3 cấp sao. Vật kính thu được gấp $(50/7)^2 = 51$ lần ánh sáng so với đồng tử. Quy tắc này giả thiết toàn bộ ánh sáng ấy vào mắt. Điều đó đúng khi chùm sáng ra khỏi thị kính không rộng hơn đồng tử, chủ đề của @exr:tel-exit-pupil.
:::

## Cấp sao giới hạn

Độ lợi cho biết kính thiên văn thấy được mờ hơn mắt bao nhiêu, nhưng ta cần một điểm xuất phát. Ngôi sao mờ nhất mà một người quan sát có thể thấy với một dụng cụ, dưới một bầu trời cho trước, là **cấp sao giới hạn**. Với mắt trong bóng tối, xa ánh đèn thành phố, nó vào khoảng $+6$; với ống nhòm, khoảng $+10$ [@fraknoi2022, Figure 17.2]. Giới hạn này phụ thuộc vào độ tối của bầu trời, độ cao của ngôi sao và mắt của người quan sát. Bài thực hành của @sec:tel-dark-sky-lab đo nó cho bầu trời của chính bạn.

::: example ex:tel-20cm (Ngôi sao mờ nhất trong kính thiên văn 20 cm)
Một mắt đã thích nghi với bóng tối thấy đến cấp sao 6,0 trong một đêm tối. Hãy ước tính ngôi sao mờ nhất mà cùng người quan sát ấy thấy qua một kính thiên văn có khẩu độ $\qty{20}{cm}$ dưới cùng bầu trời.

Độ lợi so với đồng tử $\qty{7}{mm}$ là
<!-- phb:allow N002 5 log10(200/7) = 7.28; the checker reads this log as the natural log -->
$$ \Delta m = 5 \log_{10} \frac{\qty{200}{mm}}{\qty{7}{mm}} = 5 \times 1.456 = 7.28 , $$
nên giới hạn là $6{,}0 + 7{,}28 = 13{,}3$. Đây là một mô hình: nó coi giới hạn của mắt là cố định và hao hụt trong kính thiên văn bằng không. Một kính thiên văn thật mất một phần ánh sáng ở gương và thấu kính. Ánh sáng nền của bầu trời sau ngôi sao cũng làm thay đổi giới hạn, nên kết quả là một ước tính.
:::

## Kính khúc xạ và kính phản xạ

Kính thiên văn phải đưa ánh sáng về một tiêu điểm, bằng một thấu kính hay một gương cong, @fig:tel-refractor-reflector. Một *kính thiên văn khúc xạ* dùng một thấu kính, gọi là vật kính. Hans Lippershey, Zacharias Janssen và Jacob Metius đều được ghi công phát minh loại kính này vào khoảng năm 1608. Galileo hướng một chiếc lên bầu trời năm 1610 [@fraknoi2022, Section 6.1]. Một *kính thiên văn phản xạ* dùng một gương lõm, và Newton chế tạo chiếc đầu tiên hoạt động được vào năm 1668 [@fraknoi2022, Section 6.1].

::: figure fig:tel-refractor-reflector {fig=a1-04-refractor-reflector width=1}
Sơ đồ tia sáng, không theo tỉ lệ. (a) Kính khúc xạ: vật kính đưa các tia song song từ một ngôi sao về tiêu điểm $F$, cách thấu kính một tiêu cự $f$. (b) Kính phản xạ kiểu Newton. Gương chính lõm, một parabol, gửi các tia ngược lại về phía tiêu điểm của nó. Một gương phẳng nhỏ đặt nghiêng $\qty{45}{°}$ hắt chúng ra khỏi thành ống đến $F$.
:::

Ở cả hai loại, các tia song song của một ngôi sao gặp nhau tại tiêu điểm $F$. Khoảng cách từ thấu kính hay gương đến tiêu điểm là *tiêu cự* $f$. Các kính thiên văn lớn đều là kính phản xạ, vì ba lí do. Thứ nhất, thấu kính làm lệch ánh sáng xanh lam nhiều hơn ánh sáng đỏ, nên các màu hội tụ ở những chỗ hơi khác nhau. Đó là sắc sai, và gương tránh được nó vì gương phản xạ mọi màu như nhau. Thứ hai, thấu kính phải được đỡ ở mép và võng xuống dưới sức nặng của chính nó, còn gương có thể được đỡ từ phía sau. Vì thế kính khúc xạ lớn nhất còn dùng, ở Đài thiên văn Yerkes, có thấu kính 40 inch, $\qty{1}{m}$ [@fraknoi2022, Section 6.1]. Thứ ba, gương có thể ghép từ nhiều mảnh: Keck có 36 mảnh lục giác [@fraknoi2022, Section 6.2], và ELT có 798 mảnh $\qty{1.45}{m}$ [@eso2026m1].

## Tỉ lệ ảnh

Kính thiên văn biến các góc trên bầu trời thành các khoảng cách trên mặt phẳng tiêu, và tiêu cự đặt ra tỉ lệ. Một ngôi sao trên trục cho ảnh tại tiêu điểm. Một ngôi sao ở góc nhỏ $\theta$ so với trục cho ảnh trong cùng mặt phẳng tiêu, cách trục một khoảng $s$, @fig:tel-image-scale. Tia đi qua tâm thấu kính truyền thẳng, nên $\tan\theta = s/f$, và với góc nhỏ
$$ s = f\,\theta , $$ {#eq:tel-image-scale}
với $\theta$ tính bằng radian. Tỉ lệ ảnh là $1/f$, tính bằng radian trên một đơn vị độ dài. Với $f = \qty{1}{m}$, một góc một giây cung, $\qty{4.848e-6}{rad}$, trải trên $\qty{4.848}{\mu m}$ ở mặt phẳng tiêu. Vậy tiêu cự dài hơn cho ảnh lớn hơn; Mặt Trăng tròn, rộng khoảng $\qty{0.5}{°}$, cho một ảnh rộng khoảng $\qty{17}{mm}$ với $f = \qty{2}{m}$.

::: figure fig:tel-image-scale {fig=a1-04-image-scale width=0.9}
Tỉ lệ ảnh, không theo tỉ lệ. Một thấu kính tiêu cự $f$ nhận ánh sáng song song của một ngôi sao trên trục. Nó đưa ánh sáng này về một điểm trên trục ở mặt phẳng tiêu. Ánh sáng của một ngôi sao thứ hai, ở góc $\theta$, hội tụ cách trục một khoảng $s = f\tan\theta \approx f\theta$. Góc được vẽ lớn hơn nhiều so với các ngôi sao thật.
:::

Khi nhìn bằng mắt, một thị kính tiêu cự $f_e$ làm ánh sáng song song trở lại, và các góc tăng theo độ phóng đại $f/f_e$. Độ phóng đại không mang thêm ánh sáng vào; khẩu độ mới làm điều đó. @sec:tel-misconceptions trở lại điểm này.

## Đầu thu

Mắt chỉ ghi lại một phần ánh sáng đến nó. Hecht, Shlaer và Pirenne đã đo điều này trong một phép đo kinh điển. Mắt đã thích nghi với bóng tối thấy những chớp sáng xanh lục lam mang 54 đến 148 lượng tử ánh sáng đến giác mạc [@hecht1942]. Nhưng chỉ 5 đến 14 lượng tử trong số đó được các tế bào que hấp thụ, khoảng một phần mười. Tỉ lệ các photon đến mà một đầu thu ghi lại được là *hiệu suất lượng tử* của nó. Phim ảnh ghi lại khoảng 1 phần trăm ánh sáng. Một linh kiện tích điện kép (CCD) thường ghi lại 60 đến 70 phần trăm, loại tốt nhất trên 90 phần trăm, đến các bước sóng khoảng $\qty{1}{\mu m}$ [@fraknoi2022, Section 6.3], @fig:tel-quantum-efficiency.

::: figure fig:tel-quantum-efficiency {fig=a1-04-quantum-efficiency width=0.9}
Sơ đồ có ghi chú, không phải đường đo, của hiệu suất lượng tử của mắt đã thích nghi với bóng tối, của phim ảnh và của một CCD theo bước sóng. Trục bước sóng là trục logarit. Độ cao theo văn bản: khoảng 10 phần trăm cho mắt gần $\qty{510}{nm}$ [@hecht1942] và khoảng 1 phần trăm cho phim. Một CCD tốt đạt đến khoảng 90 phần trăm, với dải kéo đến khoảng $\qty{1}{\mu m}$ [@fraknoi2022, Section 6.3]. Hình dạng các đường chỉ là phác họa.
:::

Một CCD có hiệu suất 90 phần trăm ghi lại gấp 9 lần số photon so với mắt ở 10 phần trăm. Theo @eq:tel-magnitude-difference, điều này đáng giá $2{,}5 \log_{10} 9 = 2{,}4$ cấp sao, trên cùng một kính thiên văn. CCD còn có thể thu ánh sáng trong nhiều phút hay nhiều giờ, còn mắt chỉ cộng dồn nó trong một phần nhỏ của một giây. Vì thế các vật mờ nhất được tìm thấy trên các ảnh phơi sáng lâu, không bao giờ bằng mắt.

::: check chk:tel-light-gathering
1. Một kính thiên văn có khẩu độ $\qty{70}{mm}$. Nó thu được gấp bao nhiêu lần ánh sáng so với mắt $\qty{7}{mm}$, và độ lợi của nó tính theo cấp sao là bao nhiêu?
2. Một kính thiên văn dài gấp đôi một kính khác, với cùng khẩu độ. Kính nào cho thấy những ngôi sao mờ hơn? Kính nào cho ảnh Mặt Trăng lớn hơn?
3. Vì sao @eq:tel-gain không cho độ lợi về độ sáng của một tinh vân lớn?
:::
