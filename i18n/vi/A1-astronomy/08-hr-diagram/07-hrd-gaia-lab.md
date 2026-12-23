---
title: "Thực hành: biểu đồ HR từ Gaia"
source: content/A1-astronomy/08-hr-diagram/07-hrd-gaia-lab.md
source_hash: "44a2bee3"
translator: agent:m1ch12
reviewed_by: ""
---

@fig:hrd-gaia-100pc đến từ kho dữ liệu của Gaia dưới dạng các số đếm trên một lưới, sẵn để vẽ. Bài thực hành này vẽ lại biểu đồ từ chính các ngôi sao. Bạn lấy một mẫu ngẫu nhiên các ngôi sao trong $\qty{100}{pc}$ và đổi cấp sao và thị sai của mỗi sao thành cấp sao tuyệt đối cùng sai số của nó. Rồi bạn chọn những ngôi sao nào đáng tin, và bài thực hành cho thấy lựa chọn đó làm biểu đồ thay đổi ra sao.

## Từ danh mục đến một mẫu

Gaia DR3 liệt kê 1 811 709 771 nguồn [@vallenari2023]. Một thị sai lớn hơn 10 mas đặt nguồn trong vòng $\qty{100}{pc}$, và 574 531 nguồn qua được phép thử đó. Các hàng của chúng sẽ chiếm khoảng 55 MB, quá nhiều cho dữ liệu của một cuốn sách, nên bài thực hành dùng một phần ngẫu nhiên của chúng. Gaia gán cho mỗi nguồn một số `random_index`, một hoán vị ngẫu nhiên của các số nguyên từ 0 đến 1 811 709 770. Các nguồn có `random_index` nhỏ hơn 40 000 000 là 2,21 phần trăm ngẫu nhiên của danh mục. Trong vòng $\qty{100}{pc}$ chúng là 12 665 nguồn, tức bộ dữ liệu `gaia-dr3-100pc`. Truy vấn gửi đến kho dữ liệu là hai dòng ADQL, ngôn ngữ truy vấn của nó:

```text
SELECT source_id, parallax, parallax_error, phot_g_mean_mag, bp_rp, ruwe
FROM gaiadr3.gaia_source WHERE parallax > 10 AND random_index < 40000000
```

Truy vấn này chính xác, nên lần nào nó cũng trả về cùng các hàng. Một mẫu ngẫu nhiên giữ được hình dạng của biểu đồ. Mỗi loại sao xuất hiện trong mẫu với cùng tỉ lệ như trong toàn bộ, trong phạm vi thăng giáng của phép đếm. Trong 12 665 nguồn, 1654 nguồn không có màu, và 27 nguồn trong số đó cũng không có $G$. Còn lại 11 011 sao có cả hai. @fig:hrd-lab-flow cho thấy các bước từ danh mục đến biểu đồ.

::: figure fig:hrd-lab-flow {fig=a1-08-lab-flow width=0.8}
Các bước của bài thực hành, từ danh mục Gaia DR3 [@vallenari2023] đến biểu đồ. Kho dữ liệu thực hiện ba phép cắt đầu, và chương trình của người đọc làm phần còn lại. Các số đếm là của bộ dữ liệu `gaia-dr3-100pc` và của mô phỏng `hrdiagram`.
:::

## Cấp sao tuyệt đối và sai số của nó

Cấp sao $G$ và thị sai cho cấp sao tuyệt đối qua môđun khoảng cách của @eq:dst-distance-modulus. Với $d = 1000/\varpi$ tính bằng parsec khi $\varpi$ tính bằng mas, nó có dạng
$$ M_G = G + 5 \log_{10} \varpi - 10 . $$ {#eq:hrd-gaia-mg}
Ta không trừ bụi, thứ chỉ làm một ngôi sao trong vòng $\qty{100}{pc}$ mờ đi vài phần trăm cấp sao.

Với phần lớn các sao này, sai số của $G$ chỉ vài phần nghìn cấp sao, nên sai số của $M_G$ đến từ thị sai. Một thay đổi nhỏ $\delta\varpi$ làm $\log_{10} \varpi$ dịch đi $\delta\varpi/(\varpi \ln 10)$. Do đó sai số của cấp sao tuyệt đối là
$$ \sigma_{M_G} = \frac{5}{\ln 10}\,\frac{\sigma_\varpi}{\varpi} \approx 2.17\,\frac{\sigma_\varpi}{\varpi} . $$ {#eq:hrd-gaia-error}
Nó chỉ phụ thuộc vào sai số tương đối của thị sai. Một thị sai biết đến 10 phần trăm cho $\sigma_{M_G} = 0{,}22$ mag, và một thị sai biết đến 1 phần trăm cho 0,022 mag. Công thức này là gần đúng bậc nhất: khi sai số tương đối lớn, khoảng thật của $M_G$ bị lệch, dài hơn về phía sáng. Ở 10 phần trăm, hai phía là 0,23 và 0,21 mag, gần với 0,22 mag của gần đúng bậc nhất.

::: example ex:hrd-gaia-star (Một ngôi sao giống Mặt Trời)
Ngôi sao Gaia DR3 4333742711723764224 của mẫu có $G = 7{,}7858$, $\varpi = 23{,}4505$ mas và $\sigma_\varpi = 0{,}0237$ mas. Tìm cấp sao tuyệt đối của nó và sai số.

Theo @eq:hrd-gaia-mg,
<!-- phb:allow N002 the check reads log_10 as the natural log in the absolute magnitude of the star -->
$$ M_G = 7.7858 + 5 \log_{10} 23.4505 - 10 = 7.7858 + 6.8508 - 10 = 4.637 . $$
Sai số tương đối của thị sai là $0{,}0237/23{,}4505 = 0{,}00101$, nên theo @eq:hrd-gaia-error
$$ \sigma_{M_G} = 2.17 \times 0.00101 = 0.0022 . $$
Ngôi sao ở cách $1000/23{,}4505 = \qty{42.6}{pc}$, và màu của nó là $G_\mathrm{BP} - G_\mathrm{RP} = 0{,}777$. $M_G$ của nó cách giá trị 4,635 của Mặt Trời không quá 0,002 [@pecaut2013].
:::

## Tin những ngôi sao nào

Một nguồn mờ gần giới hạn của Gaia có thị sai kém chính xác. Khoảng cách $1/\varpi$ của nó bị lệch, @fig:dst-inverse-bias, và $M_G$ của nó có sai số lớn. Cách chữa thường dùng là một phép cắt theo sai số tương đối: chỉ giữ một ngôi sao nếu $\sigma_\varpi/\varpi$ nhỏ hơn một tỉ lệ nào đó. Với 10 phần trăm, sai số của $M_G$ luôn dưới 0,22 mag. Trong 11 011 sao, 7765 sao qua được. @fig:hrd-lab-diagram cho thấy các sao qua được và các sao bị loại.

::: figure fig:hrd-lab-diagram {fig=a1-08-lab-diagram width=1 interactive=hrd-gaia-cut}
Một sao trong sáu sao của 11 011 sao của bài thực hành có $G$ và màu, từ Gaia DR3 [@vallenari2023]. Các chấm đậm qua được phép cắt $\sigma_\varpi/\varpi < 0{,}1$, còn các chấm xám nhạt thì không. Các thanh màu đỏ là $\pm\sigma_{M_G}$ của @eq:hrd-gaia-error ở những chỗ nó lớn hơn 0,05 mag. Các sao lùn trắng nằm dưới đường nét đứt $M_G = 10 + 2{,}5\,(G_\mathrm{BP} - G_\mathrm{RP})$. Vòng tròn đánh dấu Mặt Trời, một sao G2 V [@pecaut2013].
:::

## Bài thực hành

::: lab lab:hrd-gaia (Biểu đồ HR từ Gaia DR3) {kind=data data=gaia-dr3-100pc}
*Mục tiêu.* Vẽ biểu đồ HR của một mẫu ngẫu nhiên các ngôi sao trong $\qty{100}{pc}$ từ Gaia DR3, với sai số của mỗi cấp sao tuyệt đối. Tìm vị trí của Mặt Trời, bề rộng của dãy chính và tác động của phép cắt theo thị sai.

*Dữ liệu.* Tệp `sample-100pc.csv` của bộ dữ liệu `gaia-dr3-100pc` chứa 12 665 nguồn của truy vấn trên [@vallenari2023; @riello2021]. Mỗi hàng cho vị trí, `parallax` và `parallax_error` tính bằng mas, các cấp sao $G$, $G_\mathrm{BP}$ và $G_\mathrm{RP}$, màu `bp_rp` và `ruwe`. Đại lượng cuối cho biết chuyển động của một ngôi sao đơn khớp với đường đi của nguồn trên bầu trời tốt đến đâu. Nó gần bằng 1 khi khớp tốt. Để so sánh, bộ dữ liệu `gaia-dr3-hyades` chứa các thành viên của cụm Hyades trong @lab:dst-hyades [@babusiaux2018].

*Phương pháp.* (1) Giữ các hàng có $G$, có màu và có thị sai dương. (2) Giữ các sao có $\sigma_\varpi < 0{,}1\,\varpi$. (3) Tìm $M_G$ theo @eq:hrd-gaia-mg và $\sigma_{M_G}$ theo @eq:hrd-gaia-error. (4) Vẽ $M_G$ hướng xuống dưới trang theo $G_\mathrm{BP} - G_\mathrm{RP}$, cùng các thanh sai số. (5) Xếp các sao theo các ranh giới của @fig:hrd-gaia-100pc. Một ngôi sao là sao lùn trắng nếu $M_G > 10 + 2{,}5\,(G_\mathrm{BP} - G_\mathrm{RP})$, và là sao khổng lồ nếu $M_G < 2{,}5$ và $G_\mathrm{BP} - G_\mathrm{RP} > 0{,}8$; các sao còn lại tạo thành dãy chính. (6) Lấy các sao của dãy chính có màu cách màu của Mặt Trời, 0,823, không quá 0,05. Tìm trung vị và các phân vị thứ 16 và thứ 84 của $M_G$ của chúng. (7) Lặp lại các bước 2 và 5 với các phép cắt 1, 2, 5 và 20 phần trăm. Một bảng tính làm được tất cả, và mô phỏng `hrdiagram` dưới đây làm việc đó bằng Go.

*Kết quả.* Phép cắt giữ lại 7765 sao: 6523 sao trên dãy chính, 1218 sao lùn trắng và 24 sao khổng lồ. Trung vị của sai số $\sigma_{M_G}$ là 0,0084 mag, và giá trị lớn nhất là 0,217 mag, ở mép của phép cắt. Dãy chính chạy thành một dải hẹp từ $M_G \approx 1$ ở đầu lam đến $M_G \approx 15$ ở đầu đỏ. Trong khoảng 0,05 quanh màu của Mặt Trời có 146 sao của dãy chính. $M_G$ của chúng có trung vị 4,63, với các phân vị thứ 16 và thứ 84 ở 3,99 và 4,94. Mặt Trời, ở 4,635, nằm giữa dải.

Hai phân vị cách giữa dải 0,47 mag về mỗi phía. Trung vị của sai số của 146 sao này là 0,003 mag, nhỏ hơn khoảng 150 lần. Vậy bề rộng là thật: các ngôi sao khác nhau, và sai số không tạo nên dải. Các sao trường trộn lẫn nhiều tuổi và nhiều thành phần hoá học. Một số còn là những cặp sao mà Gaia thấy như một nguồn, và một cặp hai sao giống nhau sáng hơn một sao của nó $2{,}5 \log_{10} 2 = 0{,}75$ mag.

Phép cắt làm biểu đồ thay đổi, nhiều nhất là bên dưới dãy chính. Bảng cho các số của năm phép cắt.

| $\sigma_\varpi/\varpi$ dưới | giữ lại | dãy chính | sao lùn trắng | sao khổng lồ | trung vị $\sigma_{M_G}$ (mag) |
| --- | --- | --- | --- | --- | --- |
| 0,01 | 5381 | 5192 | 169 | 20 | 0,0047 |
| 0,02 | 6019 | 5730 | 265 | 24 | 0,0055 |
| 0,05 | 6515 | 6099 | 392 | 24 | 0,0062 |
| 0,1 | 7765 | 6523 | 1218 | 24 | 0,0084 |
| 0,2 | 10479 | 7246 | 3209 | 24 | 0,0196 |

Từ phép cắt 5 phần trăm đến phép cắt 10 phần trăm, có thêm 1250 sao. Trong số đó, 826 sao rơi xuống dưới đường của các sao lùn trắng. Chúng không nhập vào dải mảnh của các sao lùn trắng. Chúng lấp một mảng giữa dải đó và dãy chính, gần $M_G = 15$ và màu từ 1 đến 3: các chấm đậm có thanh sai số trong @fig:hrd-lab-diagram. Trung vị $G$ của 1250 sao thêm vào là 19,7, gần giới hạn mờ của Gaia, và 952 sao trong số đó có `ruwe` lớn hơn 1,4, tức khớp kém. Nhiều nguồn trong số đó hoàn toàn không phải sao gần, mà là những nguồn mờ ở xa có thị sai và màu bị lẫn ánh sáng của một nguồn bên cạnh [@babusiaux2018].

Ở 5 phần trăm, các sao lùn trắng chiếm 6,0 phần trăm số sao được giữ, gần với 5 đến 6 phần trăm của @fig:hrd-gaia-100pc. Biểu đồ đó loại vệt nhoè bằng các phép cắt theo trắc quang, không phải bằng một phép cắt chặt hơn theo thị sai. Một phép cắt chặt hơn cũng có cái giá của nó: ở 1 phần trăm, các sao lùn trắng mờ thật bị loại trước tiên, và tỉ lệ của chúng giảm xuống 3,1 phần trăm. Mỗi phép cắt đánh đổi những sao sạch mà nó giữ lấy những sao thật mà nó mất.

*So sánh.* Cụm Hyades cho một phép thử, @fig:hrd-lab-hyades. Trong 515 thành viên của @lab:dst-hyades, 510 sao có $G$ và màu, tất cả đều có thị sai biết chính xác hơn 3 phần trăm. $\sigma_{M_G}$ lớn nhất của chúng là 0,055 mag. Chúng tạo thành một dãy chính từ $M_G \approx 1$ xuống đến màu 4,4 gần $M_G = 14{,}5$, cùng 2 sao khổng lồ và 9 sao lùn trắng. Ở một màu cho trước, chúng trải ra khoảng 0,16 mag về mỗi phía của trung vị, bằng một phần ba bề rộng của các sao trường. Mỗi ngôi sao có thị sai riêng, nên chiều sâu của cụm không làm dải rộng ra. Các sao của cụm sinh ra cùng nhau, nên chúng có chung một tuổi và một thành phần hoá học. Dải của chúng chạy theo mép trên của dải các sao trường.

::: figure fig:hrd-lab-hyades {fig=a1-08-lab-hyades width=1}
510 thành viên của cụm Hyades có $G$ và màu, từ bộ dữ liệu `gaia-dr3-hyades` [@babusiaux2018; @vallenari2023]. Chúng được vẽ chồng lên các sao trường của @fig:hrd-lab-diagram qua được phép cắt. Các sao Hyades tạo thành một dãy chính hẹp hơn dọc theo mép trên của dải các sao trường, cùng 2 sao khổng lồ và 9 sao lùn trắng. Vòng tròn đánh dấu Mặt Trời [@pecaut2013].
:::

*Những gì phương pháp không làm được.* Gaia thấy các ngôi sao đến khoảng $G = 21$. Ở $\qty{100}{pc}$ con số đó ứng với $M_G = 21 - 5 = 16$, nên các sao lùn đỏ mờ nhất và các sao lùn trắng nguội nhất bị mất ở phần xa của hình cầu. Một phép cắt theo $\sigma_\varpi/\varpi$ loại các sao mờ trước, nên nó ưu tiên các sao gần và sáng. Bài thực hành cũng bỏ qua bụi và điểm không của thị sai, khoảng 0,02 mas, bằng 0,2 phần trăm của một thị sai 10 mas.
:::

::: simulation sim:hrd-hrdiagram (Biểu đồ bằng một chương trình) {sim=hrdiagram}
Chương trình `hrdiagram` đọc mẫu và các thành viên của cụm Hyades, rồi tìm $M_G$ và $\sigma_{M_G}$ cho mỗi ngôi sao. Nó áp dụng một phép cắt và xếp các sao vào ba nhóm. Đầu ra của nó chứa các sao của @fig:hrd-lab-diagram, các thành viên của @fig:hrd-lab-hyades và bảng các phép cắt. Các bài kiểm tra của nó kiểm @eq:hrd-gaia-mg ở 10 và 100 pc và sai số bậc nhất so với khoảng chính xác. Chúng cũng kiểm mọi số đếm của bài thực hành này. Trên trang web, @fig:hrd-lab-diagram dịch phép cắt từ 0,5 đến 30 phần trăm với cùng các số đó.
:::
