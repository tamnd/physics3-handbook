---
title: "Thực hành: định luật Hubble từ quang phổ SDSS"
source: content/A1-astronomy/11-galaxies-and-hubble-law/06-hub-sdss-lab.md
source_hash: "c645e875"
translator: agent:m1ch12
reviewed_by: ""
---

@sec:hub-hubble-law đã khớp định luật với 988 thiên hà trong cùng danh mục. Trong bài thực hành này, bạn tự dựng định luật từ hai nguồn. Khoảng cách lấy từ siêu tân tinh loại Ia trong Cosmicflows-4 [@tully2023]. Vận tốc lấy từ quang phổ của Khảo sát Bầu trời Số Sloan, mà ai cũng có thể mở ra và đo [@york2000; @almeida2023]. Bạn tìm dịch chuyển đỏ của thiên hà đầu tiên từ vạch H-alpha. Rồi bạn khớp định luật với 11 thiên hà và kiểm tra xem độ tản có khớp với các sai số không.

## Hai danh mục và mẫu thiên hà

Bộ dữ liệu `sdss-galaxies` ghép hai danh mục. Từ Cosmicflows-4, bộ dữ liệu lấy các thiên hà có môđun khoảng cách đến từ siêu tân tinh loại Ia, kèm sai số [@tully2023]. Từ Bản phát hành Dữ liệu 18 của SDSS, bộ dữ liệu lấy quang phổ và dịch chuyển đỏ của cùng thiên hà ấy, tìm trong vòng 1 giây cung quanh vị trí của thiên hà [@almeida2023].

Quy tắc chọn thiên hà được đặt trước mọi phép khớp. Quang phổ phải là quang phổ của thiên hà đang tạo sao, để vạch H-alpha sáng. Sai số của môđun khoảng cách phải không quá 0,15 mag. Rồi quy tắc chia khoảng từ 40 đến $\qty{260}{Mpc}$ thành các ngăn $\qty{20}{Mpc}$ và giữ ở mỗi ngăn thiên hà có sai số nhỏ nhất. Trong 66 ứng viên, còn lại 11, từ 44,9 đến $\qty{240.2}{Mpc}$. Quy tắc không bao giờ nhìn vào vận tốc, nên không thể chọn các thiên hà khớp tốt với đường thẳng.

Vì sao bắt đầu ở $\qty{40}{Mpc}$? Mỗi thiên hà có vận tốc riêng vài trăm kilômét trên giây chồng lên sự giãn nở. Ở $\qty{40}{Mpc}$, sự giãn nở cho chừng $\qty{2800}{km/s}$, và vận tốc riêng $\qty{300}{km/s}$ bằng 11 phần trăm giá trị đó. Ở $\qty{240}{Mpc}$ con số là 2 phần trăm. Các thiên hà gần hơn chỉ thêm độ tản và hầu như không thêm gì khác.

Dịch chuyển đỏ của SDSS là nhật tâm: chúng được đo so với Mặt Trời. Còn vận tốc ở @fig:hub-modern-law được đo so với bức xạ phông vi sóng vũ trụ. Hai loại chênh nhau đúng bằng chuyển động của Mặt Trời, vài trăm kilômét trên giây, mà Hubble đã khớp trong @eq:hub-solar-fit. Trong bài thực hành này, chuyển động đó là thêm phần nữa của độ tản.

## Dịch chuyển đỏ từ quang phổ

@fig:hub-sdss-spectrum trình bày quang phổ của thiên hà MCG 10-16-037, thiên hà thứ ba trong mẫu. Các vạch sáng đến từ khí được các sao trẻ nóng nung nóng. Cao nhất là vạch H-alpha gần $\qty{671}{nm}$ và vạch của oxy ion hóa hai lần, [O III], gần $\qty{512}{nm}$. Vạch nhỏ hơn gần $\qty{497}{nm}$ là H-beta, và hai vạch nhỏ bên cạnh H-alpha là nitơ, [N II]. Mọi vạch đều nằm xa về phía đỏ so với vị trí khi đứng yên.

SDSS cho bước sóng trong chân không, còn @sec:spc-lines cho bước sóng trong không khí. Trong chân không, mỗi bước sóng lớn hơn theo thừa số 1,000277 của mục đó. Vậy vạch H-alpha khi đứng yên nằm ở $656{,}28 \times 1{,}000277 = \qty{656.46}{nm}$.

::: figure fig:hub-sdss-spectrum {fig=a1-11-sdss-spectrum width=1}
Quang phổ của thiên hà MCG 10-16-037 từ SDSS DR18, tấm 950, sợi quang 338, trong bộ dữ liệu `sdss-galaxies` [@almeida2023]. Bước sóng tính trong chân không. (a) Toàn bộ khoảng, từ 380 đến 720 nm. Các đường đứt nét đánh dấu H-beta và H-alpha khi đứng yên, và các mũi tên dẫn tới các vạch như quan sát được. (b) Phần gần H-alpha: vạch dịch từ 656,46 đến 670,93 nm, độ dịch 14,47 nm.
:::

::: example ex:hub-lab-redshift (Dịch chuyển đỏ của MCG 10-16-037)
Tâm vạch H-alpha của MCG 10-16-037 nằm ở $\qty{670.93}{nm}$ trong chân không, @fig:hub-sdss-spectrum. Tìm dịch chuyển đỏ, vận tốc và khoảng cách của thiên hà theo định luật Hubble với $H_0 = \qty{69.68}{km/(s Mpc)}$, kết quả khớp của bài thực hành này.

Theo @eq:spc-redshift,
$$ z = \frac{\qty{670.93}{nm}}{\qty{656.46}{nm}} - 1 = 0.02204 . $$
Khi đó $v = c z = 299\,792 \times 0{,}02204 = \qty{6607}{km/s}$, và theo @eq:hub-hubble-law
$$ d = \frac{v}{H_0} = \frac{\qty{6607}{km/s}}{\qty{69.68}{km/(s Mpc)}} = \qty{94.8}{Mpc} . $$
SDSS cho $z = 0{,}02203$, tức $\qty{6604}{km/s}$, từ nhiều vạch cùng lúc. Mỗi điểm ảnh của quang phổ gần H-alpha rộng $\qty{0.16}{nm}$, chừng $\qty{70}{km/s}$. Hai kết quả khớp nhau đến phần nhỏ của điểm ảnh, vì nhiều điểm ảnh cùng chia ánh sáng của vạch. Cosmicflows-4 đặt thiên hà ở $\qty{93.0}{Mpc} \pm \qty{5.1}{Mpc}$, nên hai khoảng cách khớp nhau trong phạm vi sai số.
:::

## Trọng số cho phép khớp

Mỗi điểm có sai số trên cả hai trục. Môđun khoảng cách có sai số 0,10 đến 0,13 mag, nên theo @eq:hub-error-sum mỗi khoảng cách bất định 4,6 đến 6,0 phần trăm. Vận tốc từ SDSS chính xác đến vài kilômét trên giây, nhưng vận tốc riêng thêm chừng $\qty{300}{km/s}$. Phép khớp có trọng số gán cho thiên hà $i$ phương sai
$$ \sigma_i^2 = \sigma_{v,i}^2 + \sigma_\mathrm{p}^2 + H^2 \sigma_{d,i}^2 , $$ {#eq:hub-lab-variance}
trong đó $\sigma_{v,i}$ là sai số của vận tốc, $\sigma_\mathrm{p} = \qty{300}{km/s}$ là độ tản của các vận tốc riêng và $\sigma_{d,i}$ là sai số của khoảng cách. Số hạng cuối chuyển sai số của khoảng cách thành vận tốc dọc theo đường thẳng. Hệ số góc và sai số là
$$ H = \frac{\sum_i d_i v_i/\sigma_i^2}{\sum_i d_i^2/\sigma_i^2} , \qquad \sigma_H = \frac{1}{\sqrt{\sum_i d_i^2/\sigma_i^2}} . $$ {#eq:hub-weighted-slope}
Vì $\sigma_i$ chứa $H$, phép khớp lặp lại cho đến khi $H$ thôi thay đổi. Khi mọi $\sigma_i$ bằng nhau, phép khớp trở thành phép khớp thường của @eq:hub-slope.

Với NGC 4332, ở $\qty{44.9}{Mpc}$, số hạng $H \sigma_d$ là $\qty{146}{km/s}$, nhỏ hơn vận tốc riêng $\qty{300}{km/s}$. Với thiên hà xa nhất, ở $\qty{240.2}{Mpc}$, số hạng này là $\qty{773}{km/s}$. Các thiên hà gần bị giới hạn bởi vận tốc riêng, các thiên hà xa bởi sai số của khoảng cách.

Làm sao biết các sai số có đúng không? Cộng bình phương các phần dư, mỗi bình phương chia cho phương sai tương ứng:
$$ \chi^2 = \sum_i \frac{(v_i - H d_i)^2}{\sigma_i^2} . $$ {#eq:hub-chi2}
Nếu các sai số đúng, mỗi số hạng trung bình chừng 1. Với $n$ điểm và hệ số góc được khớp, $\chi^2$ phải nằm gần $n - 1$, số bậc tự do, xê dịch chừng $\sqrt{2(n-1)}$. Với 11 thiên hà của bài thực hành, giá trị đó là $10 \pm 4{,}5$.

## Bài thực hành

::: lab lab:hub-sdss (Định luật Hubble từ quang phổ SDSS) {kind=data data=sdss-galaxies}
*Mục tiêu.* Đo hằng số Hubble từ 11 thiên hà, với vận tốc từ quang phổ SDSS và khoảng cách từ siêu tân tinh loại Ia. Tìm sai số, và kiểm tra xem độ tản có khớp với các sai số không.

*Dữ liệu.* Tệp `galaxies.csv` của bộ dữ liệu `sdss-galaxies` có mỗi hàng cho mỗi thiên hà [@tully2023; @almeida2023]. Mỗi hàng cho tên, vị trí, tấm, ngày và sợi quang của quang phổ, và dịch chuyển đỏ `z_sdss` kèm sai số. Hàng cũng cho môđun khoảng cách `dm_snia` của Cosmicflows-4 và khoảng cách `d_mpc`, mỗi đại lượng kèm sai số. Thư mục `spectra` chứa mỗi quang phổ dưới dạng bảng bước sóng trong chân không, thông lượng và sai số. Các dịch chuyển đỏ là nhật tâm.

*Phương pháp.* (1) Với thiên hà đầu tiên, tìm vạch H-alpha trong quang phổ gần $656{,}46\,(1 + z)$ nm. Lấy tâm vạch là bước sóng trung bình, có trọng số là thông lượng trên nền liên tục. (2) Tìm $z$ theo @eq:spc-redshift và so với `z_sdss`. (3) Đặt $v = c z$ cho mỗi thiên hà, từ `z_sdss`. (4) Vẽ $v$ theo $d$, kèm sai số của $d$. (5) Khớp đường thẳng qua gốc tọa độ theo @eq:hub-slope, rồi theo @eq:hub-weighted-slope với $\sigma_\mathrm{p} = \qty{300}{km/s}$. (6) Tìm các phần dư $v - H d$, $\chi^2$ theo @eq:hub-chi2 và $t_H = 1/H$ theo @eq:hub-hubble-time. Bảng tính làm được các bước 3 đến 6, và chương trình `hubblefit` của @sim:hub-hubblefit làm các bước đó bằng Go.

*Kết quả.* Vạch H-alpha của 11 thiên hà cho $z$ lệch không quá $\qty{18}{km/s}$ so với $z$ của SDSS. Độ chênh căn quân phương là $\qty{7}{km/s}$, chừng phần mười điểm ảnh. Phép khớp thường cho $H = \qty{70.21}{km/(s Mpc)} \pm \qty{0.93}{km/(s Mpc)}$. Phép khớp có trọng số cho $H = \qty{69.68}{km/(s Mpc)} \pm \qty{1.24}{km/(s Mpc)}$, với $\chi^2 = 6{,}9$ cho 10 bậc tự do. Giá trị này nằm trong $10 \pm 4{,}5$, nên các sai số của @eq:hub-lab-variance giải thích được độ tản. Thời gian Hubble là $1/H = \qty{1.40e10}{yr}$.

@fig:hub-lab-fit trình bày các điểm và các phần dư. Phần dư căn quân phương là $\qty{487}{km/s}$, và các phần dư trải từ $\qty{-729}{km/s}$ đến $\qty{+1004}{km/s}$. Phần dư lớn nhất, $\qty{+1004}{km/s}$, thuộc về PGC 4401478 ở $\qty{225.2}{Mpc}$. Khoảng cách của thiên hà này có sai số lớn nhất trong mẫu, $\qty{13.5}{Mpc}$, tương ứng $\qty{941}{km/s}$, nên điểm nằm cách đường thẳng chừng bằng độ lệch chuẩn. NGC 4332, ở $\qty{44.9}{Mpc}$, chuyển động chậm hơn đường thẳng $\qty{364}{km/s}$. Đó là phần dư lớn nhất so với vận tốc của thiên hà, 12 phần trăm, đúng như phép cắt ở $\qty{40}{Mpc}$ dự kiến.

::: figure fig:hub-lab-fit {fig=a1-11-lab-fit width=1}
Định luật Hubble từ 11 thiên hà của bài thực hành, trong bộ dữ liệu `sdss-galaxies` [@tully2023; @almeida2023]. (a) Vận tốc $v = c z$ từ dịch chuyển đỏ nhật tâm của SDSS, theo khoảng cách siêu tân tinh của Cosmicflows-4 kèm sai số. Đường thẳng là phép khớp có trọng số $v = \qty{69.68}{km/(s Mpc)}\, d$. (b) Các phần dư $v - H d$. Mỗi thanh là $H \sigma_d$, sai số của khoảng cách chuyển thành vận tốc. Dải đánh dấu $\pm\qty{300}{km/s}$, độ tản của các vận tốc riêng. NGC 4332 là thiên hà gần nhất.
:::

*So sánh.* Phép khớp với cả 988 thiên hà có siêu tân tinh ở @sec:hub-hubble-law cho $\qty{73.39}{km/(s Mpc)} \pm \qty{0.17}{km/(s Mpc)}$. Bài thực hành thấp hơn 3,7, gấp ba lần sai số của chính bài thực hành. Cả hai dùng cùng các khoảng cách, nên điểm không của Cosmicflows-4 không thể gây ra khoảng chênh. Hai điều khác nhau: vận tốc trong bài thực hành đo so với Mặt Trời, còn vận tốc của 988 thiên hà đo so với phông vũ trụ. Bài thực hành cũng chỉ có 11 thiên hà, được chọn vì sai số khoảng cách nhỏ chứ không ngẫu nhiên. Khoảng chênh ba lần sai số hiếm khi xảy ra do tình cờ, và bài thực hành này không thể cho biết nguyên nhân nào lớn hơn.

Bản thân Cosmicflows-4 cho $H_0 = \qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$ từ độ tản, với sai số hệ thống có thể chừng 3 [@tully2023]. Bài thực hành cũng mang sai số hệ thống đó, vì các khoảng cách dựa trên cùng điểm không. Theo @eq:hub-zero-point, điểm không dịch 0,1 mag sẽ làm giá trị của bài thực hành dịch gần 5 phần trăm. Vì vậy bài thực hành không thể phân xử giữa 67,4 của Planck và 73,04 của SH0ES ở @sec:hub-distance-ladder.

*Điều phương pháp không làm được.* Bài thực hành không đo khoảng cách nào: mọi khoảng cách đến từ Cosmicflows-4 và điểm không của danh mục này, qua các bậc của @fig:hub-ladder. Mười một thiên hà cho sai số 1,8 phần trăm, nhưng điểm không đáng giá chừng 4 phần trăm. Vận tốc $c z$ chỉ là vận tốc thường khi $z$ nhỏ. Ở $z = 0{,}057$, giá trị lớn nhất trong mẫu, hiệu chỉnh bậc nhất của @sec:hub-hubble-law chừng 4 phần trăm (Chương 12). Các vận tốc riêng và chuyển động của Mặt Trời giới hạn mỗi thiên hà ở mức vài trăm kilômét trên giây.
:::
