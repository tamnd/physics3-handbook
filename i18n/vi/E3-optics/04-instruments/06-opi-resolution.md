---
title: Chi tiết nhỏ tới đâu
source: content/E3-optics/04-instruments/06-opi-resolution.md
source_hash: "39184a73"
translator: agent
reviewed_by: ""
---

Với tiêu cự ngắn hơn, số bội giác ở các mục trước có thể tăng mãi, nhưng chi tiết trong ảnh thì không. Có hai giới hạn chặn nó lại. Ánh sáng là sóng, nên lỗ chắn trải mỗi điểm của ảnh thành một vết nhỏ. Và ảnh rơi trên các tế bào hay điểm ảnh có kích thước hữu hạn. Mục này tìm cả hai giới hạn cho mắt, kính hiển vi và camera điện thoại.

## Giới hạn nhiễu xạ

Thấu kính không bao giờ hội tụ một điểm thành đúng một điểm. Lỗ chắn cắt bớt sóng, nên ảnh của một điểm là ảnh nhiễu xạ Airy, một đĩa sáng có các vòng mờ bao quanh. Chương 4 của A1 trình bày hình này (@sec:tel-resolution), và Chương 10 suy ra nó. Vòng tối đầu tiên nằm ở góc $1{,}22\,\lambda/D$ tính từ tâm. Hai điểm vừa được thấy tách rời khi tâm ảnh của điểm này rơi vào vòng tối đầu tiên của ảnh điểm kia. Đó là tiêu chuẩn Rayleigh. Khi đó góc giữa hai điểm là giới hạn Rayleigh của @eq:tel-rayleigh,
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} . $$
Ở khoảng cách $f$ sau ống kính, góc này trở thành bán kính của đĩa Airy trên cảm biến, $f\theta_\mathrm{R}$. Với @eq:opi-f-number,
$$ r_\mathrm{A} = 1.22\,\lambda N . $$ {#eq:opi-airy-radius}
Kích thước của vết trên cảm biến chỉ phụ thuộc vào số f. Ở f/1,8 và \qty{550}{nm}, nó là \qty{1.2}{\micro m}, còn ở f/8 là \qty{5.4}{\micro m}. Vậy khép màn chắn để có độ sâu trường ảnh lớn hơn thì phải trả giá bằng chi tiết.

::: example ex:opi-eye-resolution (Độ phân giải của mắt với đồng tử 3 mm)
Ban ngày, đồng tử của mắt rộng khoảng \qty{3}{mm}. Tìm giới hạn Rayleigh của mắt ở \qty{550}{nm}, giữa dải ánh sáng nhìn thấy. Đĩa Airy trên màng lưới lớn bao nhiêu?

*Ước lượng.* $\lambda/D \approx 0{,}55 \times 10^{-6}/(3 \times 10^{-3}) \approx 2 \times 10^{-4}$ rad, nhỏ hơn một phút góc một chút.

*Lời giải.* $\theta_\mathrm{R} = 1{,}22 \times 550 \times 10^{-9}/(3 \times 10^{-3}) = 2{,}24 \times 10^{-4}$ rad, tức $0{,}77'$ hay $46''$. Theo @eq:opi-retina, mắt rút gọn biến góc này thành $\qty{16.7}{mm} \times 2{,}24 \times 10^{-4} = \qty{3.7}{\micro m}$ trên màng lưới. Đó là bán kính của đĩa Airy.

*Kiểm tra.* Chương 4 của A1 cũng tìm được $46''$ cho đồng tử này (@sec:tel-resolution). Ban đêm, đồng tử \qty{7}{mm} sẽ cho $0{,}33'$. Nhưng mép của đồng tử rộng thêm vào các quang sai ở @sec:lns-aberrations, nên ban đêm mắt không thấy chi tiết nào nhỏ hơn.
:::

Kính hiển vi quan sát vật ở sát vật kính, không phải vật ở xa. Áp dụng cùng quy tắc cho hình nón tia ở @eq:opi-na. Ta được khoảng cách nhỏ nhất giữa hai điểm mà vật kính còn cho thấy tách rời,
$$ d_\mathrm{min} = \frac{0.61\,\lambda}{\mathrm{NA}} . $$ {#eq:opi-microscope-limit}
Chương 10 cho thấy hệ số 0,61 từ đâu ra. Ở \qty{550}{nm}, vật kính khô với $\mathrm{NA} = 0{,}65$ tách được các điểm cách nhau \qty{0.52}{\micro m}. Vật kính dầu với $\mathrm{NA} = 1{,}25$ đạt tới \qty{0.27}{\micro m}, khoảng nửa bước sóng.

Số bội giác lớn hơn không vượt qua được giới hạn này, vì nó chỉ phóng to ảnh đã bị nhòe. Mắt thấy hai điểm tách rời khi chúng cách nhau khoảng $1'$, tức \qty{73}{\micro m} ở \qty{25}{cm}. Để cho thấy \qty{0.27}{\micro m} thành \qty{73}{\micro m}, kính hiển vi cần $M_\mathrm{A} \approx 270$. Người dùng thích số bội giác lớn hơn thế hai tới bốn lần, để mắt khỏi phải căng. Vượt quá khoảng 1000 lần khẩu độ số, ảnh lớn lên nhưng không cho thấy gì mới. Đó là số bội giác vô ích.

## Các tế bào của màng lưới

Ảnh trên màng lưới được các tế bào thu nhận. Ở giữa điểm vàng, các tế bào nón, loại tế bào nhìn ban ngày, xếp sít nhau theo mạng lục giác. Ở đó mật độ tế bào nón trung bình khoảng 199 000 trên mỗi milimét vuông. Mật độ này thay đổi từ 100 000 tới 324 000 tùy người [@curcio1990]. Trong mạng như vậy, tâm các tế bào cách nhau khoảng \qty{2.4}{\micro m}. Theo @eq:opi-retina, khoảng cách này ứng với $2{,}4/16\,700 = 1{,}44 \times 10^{-4}$ rad, tức $0{,}50'$.

Mẫu vạch tối và sáng xen nhau cần ít nhất một tế bào trên mỗi vạch tối và một tế bào trên mỗi vạch sáng. Vậy mẫu vạch mịn nhất mà các tế bào nón ghi nhận được có chu kì bằng hai tế bào, \qty{4.8}{\micro m}, tức khoảng $1{,}0'$. Đĩa Airy của đồng tử \qty{3}{mm} có bán kính \qty{3.7}{\micro m}, khoảng một tế bào rưỡi (@fig:opi-airy-cones). Quang học và tế bào đặt ra giới hạn gần như nhau. Tế bào mịn hơn hay ảnh nét hơn có giúp được không? Tế bào mịn hơn chỉ thấy vết nhòe của quang học. Còn ảnh nét hơn sẽ rơi trên các tế bào quá thô để ghi nhận chi tiết ấy.

::: figure fig:opi-airy-cones {fig=e3-04-airy-cones width=0.8}
Các tế bào nón ở giữa điểm vàng, vẽ thành mạng lục giác với tâm cách nhau \qty{2.4}{\micro m}. Ảnh của hai điểm sáng nằm chồng lên trên. Mỗi ảnh là một đĩa Airy bán kính \qty{3.7}{\micro m}, với đồng tử \qty{3}{mm} ở \qty{550}{nm}. Hai điểm cách nhau $0{,}77'$ ở mắt, đúng giới hạn Rayleigh, nên hai đĩa cách nhau \qty{3.7}{\micro m} trên màng lưới.
:::

## Bảng Snellen

Năm 1862, Herman Snellen in các chữ cái để kiểm tra thị lực [@snellen1862]. Mỗi chữ chiếm một hình vuông có kích thước góc $5'$ ở mắt, còn các nét chữ và khe giữa chúng rộng $1'$ (@fig:opi-snellen). Mắt bình thường đọc được các chữ có kích thước góc $5'$ ở khoảng cách kiểm tra. Ở \qty{6}{m}, chữ như vậy cao $\qty{6}{m} \times 5 \times 2{,}91 \times 10^{-4} = \qty{8.7}{mm}$.

::: figure fig:opi-snellen {fig=e3-04-snellen width=1}
(a) Chữ E của bảng Snellen trên lưới năm nhân năm ô vuông [@snellen1862]. Chữ có kích thước góc $5'$ ở mắt, còn mỗi nét và mỗi khe có kích thước góc $1'$. (b) Mắt cách chữ \qty{6}{m}, không theo tỉ lệ. Chữ cao \qty{8.7}{mm}. (c) Ảnh của một nét chữ trên màng lưới, rộng \qty{4.9}{\micro m}, so với các tế bào nón ở @fig:opi-airy-cones.
:::

Thị lực được viết thành phân số. Tử số là khoảng cách kiểm tra, mẫu số là khoảng cách tại đó các chữ nhỏ nhất đọc được có kích thước góc $5'$. Mắt bình thường có thị lực 6/6, tức 20/20 khi đo bằng đơn vị foot. Người ở \qty{6}{m} chỉ đọc được những chữ mà mắt bình thường đọc được ở \qty{12}{m} có thị lực 6/12. Một nét $1'$ cho trên màng lưới một vạch rộng $\qty{16.7}{mm} \times 2{,}91 \times 10^{-4} = \qty{4.9}{\micro m}$, bằng hai tế bào nón. Phút góc của Snellen được tìm ra bằng cách thử trên người. Vậy mà nó khớp với mẫu vạch mịn nhất của tế bào nón và với giới hạn nhiễu xạ của đồng tử \qty{3}{mm}. Nhiều mắt trẻ còn tốt hơn một chút và đọc được dòng 6/5.

## Điểm ảnh của cảm biến

Cảm biến ảnh ghi lại ảnh trên một lưới vuông gồm các điểm ảnh. Cảm biến điện thoại 12 triệu điểm ảnh có 4032 nhân 3024 điểm ảnh. Cảm biến điện thoại ở @sec:opi-camera có đường chéo \qty{7.1}{mm}, kích thước \qty{5.68}{mm} nhân \qty{4.26}{mm}. Vì vậy các điểm ảnh cách nhau \qty{1.41}{\micro m}. Ở f/1,8, @eq:opi-airy-radius cho đĩa Airy bán kính \qty{1.2}{\micro m}, gần bằng kích thước một điểm ảnh. Vậy nhiều điểm ảnh hơn có cho ảnh nét hơn không? Cảm biến 48 triệu điểm ảnh cùng kích thước có các điểm ảnh cách nhau \qty{0.70}{\micro m}. Khi đó đường kính đĩa Airy trùm khoảng ba điểm ảnh. Lúc này ống kính, chứ không phải điểm ảnh, quyết định chi tiết nhỏ nhất, và điểm ảnh nhỏ hơn nữa không thêm được gì. Khi thiếu sáng, các điện thoại như vậy thường gộp mỗi nhóm bốn điểm ảnh thành một. Cách này giảm nhiễu nhưng bỏ đi việc lấy mẫu mịn hơn.

Camera lớn có điểm ảnh lớn hơn, thường cách nhau 4 tới \qty{6}{\micro m}. Ở f/8, đĩa Airy của camera này có bán kính \qty{5.4}{\micro m}, cỡ một điểm ảnh. Vậy khép màn chắn nhỏ hơn để tăng độ sâu trường ảnh (@sec:opi-camera) sẽ bắt đầu làm mất chi tiết vì nhiễu xạ.

::: check chk:opi-resolution
1. Tìm giới hạn Rayleigh của kính thiên văn có $D = \qty{100}{mm}$ ở \qty{550}{nm}, tính bằng giây góc.
2. Tìm bán kính đĩa Airy trên cảm biến ở f/4 và \qty{550}{nm}.
3. Một vật kính có $\mathrm{NA} = 0{,}25$. Tìm khoảng cách nhỏ nhất mà nó cho thấy tách rời ở \qty{550}{nm}.
4. Chữ của dòng 6/6 trên bảng cách mắt \qty{3.0}{m} cao bao nhiêu?
5. Vì sao cảm biến có điểm ảnh nhỏ hơn không phải lúc nào cũng cho ảnh nét hơn?
:::
