---
title: Định luật Leavitt
source: content/A1-astronomy/11-galaxies-and-hubble-law/02-hub-cepheids.md
source_hash: "00000000"
translator: agent:m1ch12
reviewed_by: ""
---

Ngôi sao Z Lacertae, trong chòm Thằn Lằn nhỏ bé, không bao giờ đứng yên. Gaia đã đo nó 52 lần trong 992 ngày, và @fig:hub-light-curve gấp các điểm ấy lên một chu kì 10,886 ngày. Sao sáng lên nhanh và mờ đi chậm, rồi chu trình lặp lại đều đặn như một chiếc đồng hồ. Một ngôi sao có nhịp đều như thế có thể đo khoảng cách đến một thiên hà. Mục này cho thấy cách làm.

::: figure fig:hub-light-curve {fig=a1-11-light-curve width=0.8}
Đường cong ánh sáng của sao Cepheid Z Lacertae theo Gaia DR3 [@vallenari2023]. 52 cấp sao trong dải $G$, đo trong 992 ngày, được gấp theo chu kì 10,886 ngày. Pha 0 là điểm sáng nhất. Mỗi điểm được vẽ hai lần, ở pha của nó và một chu kì sau đó, để hiện ra hai chu kì. Các điểm trải trên 0,73 cấp sao, từ $G = 7{,}65$ đến 8,38.
:::

## Những ngôi sao có nhịp đều

**Sao biến quang Cepheid** là một sao khổng lồ hay siêu khổng lồ phồng lên và co lại với một chu kì cố định. Ánh sáng của sao tăng giảm theo một chu trình đều đặn. Lớp sao này mang tên $\delta$ Cephei, sao mà John Goodricke phát hiện sự biến đổi vào năm 1784. Nó đi hết một chu trình trong 5,4 ngày [@fraknoi2022, Section 19.3]. Phần lớn sao Cepheid có chu kì từ 3 đến 50 ngày, và ánh sáng biến đổi từ vài phần trăm đến 10 lần [@fraknoi2022, Section 19.3].

Z Lac là một thành viên điển hình của lớp. Qua một chu trình, thông lượng trong dải $G$ thay đổi 2 lần, theo @eq:tel-flux-ratio với 0,73 cấp sao. 52 phép đo trải trên 91 chu trình. Một sai số nhỏ trong chu kì cộng dồn qua các chu trình và làm nhòe đường cong, như @exr:hub-trial-period cho thấy.

## 25 ngôi sao của Leavitt

Tại Đài thiên văn Đại học Harvard, Henrietta Swan Leavitt tìm các sao biến quang trên ảnh chụp hai Đám Mây Magellan. Năm 1908, bà lập danh sách 1777 sao, và nhận thấy rằng "các sao biến quang sáng hơn có chu kì dài hơn" [@leavitt1908, p. 107]. Năm 1912, bà đưa ra chu kì của 25 sao biến quang trong Đám Mây Magellan Nhỏ, từ 1,25 đến 127 ngày [@leavitt1912].

Lập luận của bà ngắn gọn. Các sao trong cùng một đám mây ở cách ta gần như cùng một khoảng, nên tỉ số thông lượng của chúng bằng tỉ số độ trưng. Theo lời bà, "chu kì của chúng dường như gắn với lượng ánh sáng thật mà chúng phát ra" [@leavitt1912, p. 3]. @fig:hub-leavitt vẽ bảng của bà theo hai cách. Theo chính chu kì, các điểm uốn thành một đường cong. Theo lôgarit của chu kì, chúng nằm gần một đường thẳng.

::: figure fig:hub-leavitt {fig=a1-11-leavitt width=1}
25 sao Cepheid của Leavitt trong Đám Mây Magellan Nhỏ, lấy từ Bảng I của Harvard Circular 173 [@leavitt1912], trong bộ dữ liệu `leavitt1912`. Các chấm cho cấp sao chụp ảnh lúc sáng cực đại (tô đặc) và lúc sáng cực tiểu (rỗng), sáng hơn ở phía trên. (a) Theo chu kì $P$, như trong hình đầu tiên của bà. (b) Theo $\log_{10}(P/\qty{1}{d})$, như trong hình thứ hai của bà. Các đường là những đường khớp bình phương tối thiểu của @lab:hub-leavitt, chúng là các đường cong trong (a).
:::

Mối liên hệ như thế giữa chu kì và độ sáng là **hệ thức chu kì-độ trưng**: chu kì của sao Cepheid càng dài thì sao càng sáng. Leavitt đã biểu diễn nó bằng con số, và bạn cũng có thể làm vậy, với bài thực hành dưới đây.

::: lab lab:hub-leavitt (Định luật Leavitt từ chính bảng của bà) {kind=data data=leavitt1912}
*Mục tiêu.* Khớp một đường thẳng với các cấp sao của Leavitt theo lôgarit của chu kì. Tìm xem sao Cepheid sáng hơn bao nhiêu sau mỗi bước chu kì.

*Dữ liệu.* Bộ dữ liệu `leavitt1912` là bản chép lại Bảng I của Harvard Circular 173 [@leavitt1912]. Với mỗi sao trong 25 sao, nó cho chu kì theo ngày và cấp sao chụp ảnh lúc cực đại và lúc cực tiểu. Các chu kì chạy từ 1,25 đến 127 ngày, và độ chênh từ cực đại đến cực tiểu từ 0,7 đến 1,9 cấp sao.

*Phương pháp.* (1) Tính $x = \log_{10}(P/\qty{1}{d})$ cho mỗi sao. (2) Khớp $m = a + b x$ bằng phương pháp bình phương tối thiểu, lần thứ nhất với các cấp sao lúc cực đại và lần thứ hai với các cấp sao lúc cực tiểu. (3) Tìm độ tản của các điểm quanh mỗi đường, là căn bậc hai của trung bình bình phương các hiệu. (4) Lặp lại với ánh sáng trung bình, là trung bình của cấp sao lúc cực đại và lúc cực tiểu.

*Phân tích.* Các đường khớp cho
$$ m_\mathrm{max} = 15.56 - 2.02\,x , \qquad m_\mathrm{min} = 16.77 - 2.05\,x , $$
với độ tản 0,26 và 0,28 cấp sao. Với ánh sáng trung bình, đường là $m = 16{,}16 - 2{,}03\,x$, với độ tản 0,22 cấp sao. Các hệ số góc khớp nhau trong phạm vi sai số, nên các sao giữ khoảng biến đổi ánh sáng gần như nhau ở mọi chu kì. Một ngôi sao có chu kì gấp mười lần sáng hơn chừng 2,0 cấp sao, tức gấp 6,4 lần về thông lượng lúc cực đại. Một cấp sao về độ sáng ứng với một bước $1/2{,}02 = 0{,}50$ trong $\log_{10} P$.

*So sánh.* Leavitt thấy rằng lôgarit của chu kì tăng chừng 0,48 cho mỗi cấp sao về độ sáng [@leavitt1912, p. 2]. Đường khớp của bạn cho 0,50. Ngôi sao sáng nhất của bà, chu kì 127 ngày, đạt cực đại ở cấp sao 11,2, và sao có chu kì ngắn nhất, 1,25 ngày, ở 14,8. Đó là chênh lệch 27,5 lần về độ trưng. Bà hi vọng rằng "thị sai của một vài sao biến quang loại này có thể được đo" [@leavitt1912, p. 3]. Phần cuối của mục này cho thấy hi vọng ấy đã đi đến đâu.
:::

## Vì sao các sao đập nhịp

Sao Cepheid thay đổi cả kích thước lẫn ánh sáng. Các vạch phổ của sao dịch qua lại theo hiệu ứng Doppler của @eq:spc-radial-velocity, khi bề mặt sao chuyển động ra và vào. Màu của sao cũng thay đổi, nên nhiệt độ tăng giảm theo chu trình [@fraknoi2022, Section 19.3]. Ngôi sao ngân lên như một quả chuông, với những sóng âm chạy qua nó từ bề mặt vào tâm rồi trở ra.

Một ngôi sao đang ngân mất năng lượng vì ma sát, nên phải có gì đó đẩy nó ở mỗi chu trình. Trong sao Cepheid, cú đẩy đến từ một lớp gần bề mặt, nơi heli bị ion hóa một phần [@carroll2007, Chapter 14]. Khi sao bị nén, lớp này trở nên đục hơn và giữ lại dòng nhiệt đang thoát ra. Nhiệt bị giữ lại làm tăng áp suất và đẩy lớp ra ngoài. Khi nở ra, lớp trở nên trong hơn, để nhiệt thoát đi rồi rơi trở lại, và chu trình bắt đầu lại. Lớp này hoạt động như van của một động cơ hơi nước.

Chu kì suy ra từ thời gian sóng âm đi qua ngôi sao. Sóng âm truyền với tốc độ do áp suất và khối lượng riêng của khí quyết định. Trong một ngôi sao được chính lực hấp dẫn của nó giữ cân bằng, thời gian đi qua ấy gần bằng thời gian rơi tự do. Cả hai chỉ phụ thuộc vào khối lượng riêng trung bình $\bar\rho$ [@carroll2007, Chapter 14]:
$$ P \sim \frac{1}{\sqrt{G \bar\rho}} , \qquad \bar\rho = \frac{3 M}{4 \pi R^3} . $$ {#eq:hub-pulsation}
Với Mặt Trời, $\bar\rho = \qty{1410}{kg/m^3}$, thời gian ấy là $\qty{3260}{s}$, tức 54 phút. Lấy một ngôi sao có khối lượng gấp 5 lần Mặt Trời và bán kính gấp 50 lần. Khối lượng riêng trung bình của sao nhỏ hơn 25 000 lần. Chu kì dài hơn 158 lần, chừng 6 ngày, giống như các sao Cepheid thật.

Bây giờ định luật trở nên dễ hiểu. Sao Cepheid có bán kính lớn hơn thì có bề mặt lớn hơn, nên sáng hơn ở cùng nhiệt độ (@eq:str-luminosity-radius). Nó cũng có khối lượng riêng trung bình nhỏ hơn, nên đập nhịp chậm hơn. Vì thế các sao Cepheid có độ trưng lớn có chu kì dài.

## Điểm không

Định luật Leavitt so sánh các sao Cepheid với nhau. Nó nói rằng một sao chu kì 30 ngày sáng hơn một sao chu kì 3 ngày bấy nhiêu lần. Để có khoảng cách, ta cần cấp sao tuyệt đối của ít nhất một sao Cepheid, tức điểm không của định luật. Thị sai sẽ cho điểm không ấy, như Leavitt hi vọng. Nhưng các sao Cepheid ở @fig:hub-pl-gaia đều có thị sai dưới 1,5 mili giây cung, quá nhỏ đối với kính thiên văn thời đó [@trimble1995, p. 1141].

Năm 1913, Ejnar Hertzsprung dùng chuyển động riêng của các sao Cepheid gần thay cho thị sai [@hertzsprung1913]. Tính trung bình, các sao gần hơn chuyển động nhanh hơn trên bầu trời, nên chuyển động của một nhóm sao cho khoảng cách trung bình của nhóm. Với điểm không này, ông đưa ra khoảng cách đầu tiên đến Đám Mây Magellan Nhỏ. Về sau Shapley cũng cố định điểm không theo cùng cách thống kê ấy, từ một nhúm sao Cepheid trong đĩa Ngân Hà [@trimble1995, p. 1140]. Đây là điểm không mà Hubble dùng cho M31.

Điểm không ấy sai. Walter Baade tìm ra sai lầm sau khi ông hướng kính thiên văn mới 200 inch vào M31. Các sao Cepheid trong đĩa Ngân Hà hóa ra sáng hơn điểm không cũ hơn một cấp sao [@trimble1995, p. 1141]. Mọi khoảng cách tính từ sao Cepheid đều đã quá nhỏ, kể cả M31, như các ví dụ dưới đây cho thấy.

Ngày nay Gaia đo trực tiếp thị sai của hàng trăm sao Cepheid trong Ngân Hà. @fig:hub-pl-gaia dùng 230 sao trong số đó, mỗi sao có thị sai lớn hơn sai số ít nhất mười lần [@cruzreyes2023; @vallenari2023]. Với thị sai $\varpi$ tính bằng mili giây cung, @eq:dst-parallax và @eq:dst-distance-modulus cho cấp sao tuyệt đối
$$ M_V = m_V - A_V + 5 \log_{10}(\varpi/\qty{1}{mas}) - 10 , $$ {#eq:hub-mv-parallax}
trong đó $A_V$ là độ mờ đi do bụi. Ở đây $A_V = 3{,}1\,E(B-V)$, từ độ đỏ hóa $E(B-V)$ của mỗi sao, là lượng mà bụi đã làm tăng chỉ số màu $B - V$ (@sec:hrd-colour-temperature) [@groenewegen2018].

::: figure fig:hub-pl-gaia {fig=a1-11-pl-gaia width=0.8}
Định luật Leavitt cho 230 sao Cepheid của Ngân Hà: cấp sao tuyệt đối $M_V$ theo @eq:hub-mv-parallax, vẽ theo $\log_{10}(P/\qty{1}{d})$, sáng hơn ở phía trên. Các thị sai là của Gaia DR3 [@vallenari2023] với hiệu chỉnh mà Cruz Reyes và Anderson dùng [@cruzreyes2023], mỗi thị sai lớn ít nhất gấp mười lần sai số. Các cấp sao và độ đỏ hóa lấy từ Groenewegen [@groenewegen2018], trong bộ dữ liệu `cepheids-gaia`. Các thanh là sai số chỉ do thị sai. Đường liền là đường khớp @eq:hub-period-luminosity, và đường nét đứt là định luật của Cruz Reyes và Anderson [@cruzreyes2023, Table 11]. Z Lac được đánh dấu.
:::

Các điểm nằm dọc một đường thẳng với độ tản 0,32 cấp sao. Một đường khớp bình phương tối thiểu có trọng số cho một định luật nay đã được đo, chứ không phải giả định.

::: law law:hub-leavitt (Định luật Leavitt) {evidence=lab:hub-leavitt lean="none: a measured law"}
Cấp sao tuyệt đối trung bình của một sao Cepheid cổ điển nằm trên một đường thẳng theo lôgarit của chu kì. Chu kì càng dài thì sao càng sáng. Với các sao Cepheid của Ngân Hà trong dải $V$, đường khớp với @fig:hub-pl-gaia là @eq:hub-period-luminosity.
:::

Đường khớp, với chu kì $P$ tính theo ngày, là
$$ M_V = -3.96 - 2.42 \left[ \log_{10}(P/\qty{1}{d}) - 1 \right] , $$ {#eq:hub-period-luminosity}
với sai số 0,01 ở điểm không và 0,04 ở hệ số góc. Sao Cepheid chu kì 10 ngày có $M_V = -3{,}96$, và mỗi lần chu kì tăng gấp mười thì sao sáng thêm 2,42 cấp sao, tức gấp 9,3 lần về độ trưng. Độ tản 0,32 cấp sao quanh đường là thật, vì sai số của các thị sai nhỏ hơn, với trung vị 0,09 cấp sao. Các sao Cepheid thật có cùng chu kì khác nhau đôi chút về nhiệt độ và khối lượng.

Z Lac nằm gần đường. Thị sai 0,510 mili giây cung cho $\qty{1961}{pc}$, và với $A_V = 1{,}09$, cấp sao tuyệt đối của sao là $-4{,}13$. Định luật cho $-4{,}05$ ứng với chu kì của sao, và do đó khoảng cách $\qty{1886}{pc}$, nhỏ hơn 4 phần trăm.

Đường nét đứt ở @fig:hub-pl-gaia là định luật đã công bố từ cùng các sao ấy, và nó cao hơn 0,41 cấp sao. Đường khớp của ta đơn giản. Cruz Reyes và Anderson dùng một định luật bụi khác, làm $A_V$ lớn hơn cho các sao này. Họ cũng tìm thấy một độ lệch nhỏ trong thị sai của các sao sáng, 0,022 mili giây cung, và trừ nó đi [@cruzreyes2023]. Trong đường khớp của ta, định luật bụi của họ làm điểm không sáng hơn 0,25 cấp sao và độ lệch làm sáng thêm 0,12. Một lựa chọn trông nhỏ làm khoảng cách thay đổi 21 phần trăm, và vì thế công việc cẩn thận phải kiểm tra từng bước.

## Ngọn nến chuẩn

**Ngọn nến chuẩn** là một vật mà ta biết độ trưng, nên thông lượng của nó cho biết khoảng cách. Sao Cepheid là một ngọn nến chuẩn, khi đã biết chu kì. Đọc chu kì từ đường cong ánh sáng, lấy $M_V$ từ định luật và $m_V$ từ ánh sáng trung bình, rồi giải @eq:dst-distance-modulus để tìm khoảng cách:
$$ d = \qty{10}{pc} \times 10^{(m_V - M_V)/5} . $$ {#eq:hub-cepheid-distance}
Phần lớn sao Cepheid phát ra ánh sáng gấp 1000 đến 10 000 lần Mặt Trời [@fraknoi2022, Section 19.3], nên chúng hiện ra được trong các thiên hà khác. Kính viễn vọng Không gian Hubble đã đo các sao Cepheid ở xa đến 108 triệu năm ánh sáng, chừng $\qty{33}{Mpc}$ [@fraknoi2022, Section 26.4].

::: example ex:hub-cepheid-distance (Sao Cepheid chu kì 10 ngày)
Một sao Cepheid trong một đám sao ở xa có chu kì 10 ngày và cấp sao trung bình $m_V = 15{,}0$. Tìm khoảng cách đến sao, không có bụi.

Chu kì cho $\log_{10}(P/\qty{1}{d}) = 1$, nên theo @eq:hub-period-luminosity, $M_V = -3{,}96$. Môđun khoảng cách là $m_V - M_V = 15{,}0 + 3{,}96 = 18{,}96$. Theo @eq:hub-cepheid-distance,
$$ d = \qty{10}{pc} \times 10^{18.96/5} = \qty{10}{pc} \times 10^{3.792} = \qty{61900}{pc} \approx \qty{62}{kpc} . $$
Đó gần bằng khoảng cách đến Đám Mây Magellan Nhỏ, $\qty{64}{kpc}$ [@mcconnachie2012], nơi Leavitt tìm thấy các sao của bà.
:::

::: example ex:hub-andromeda-distance (Sao Cepheid của Hubble và khoảng cách đến Andromeda)
Sao Cepheid V1 của Hubble trong M31 có chu kì 31,4 ngày và cấp sao trung bình gần $m_V = 19{,}4$ [@templeton2011]. Tìm khoảng cách đến M31 từ @eq:hub-period-luminosity, không có bụi. So sánh với giá trị năm 1929 của Hubble và với giá trị ngày nay.

Ở đây $\log_{10} 31{,}4 = 1{,}497$, nên @eq:hub-period-luminosity cho
$$ M_V = -3.96 - 2.42 \times 0.497 = -5.16 . $$
Môđun khoảng cách là $19{,}4 + 5{,}16 = 24{,}56$, nên
$$ d = \qty{10}{pc} \times 10^{24.56/5} = \qty{817000}{pc} = \qty{817}{kpc} . $$
Một ngôi sao cho giá trị lớn hơn 4 phần trăm so với giá trị ngày nay $\qty{783}{kpc} \pm \qty{25}{kpc}$ [@mcconnachie2012]. Hubble tìm được môđun khoảng cách 22,2 cho M31, tức $\qty{275}{kpc}$ [@hubble1929m31, p. 123]. Khoảng cách ngày nay có môđun 24,47, lớn hơn 2,27 cấp sao, tức gấp 2,85 lần về khoảng cách. Hubble đo M31 so với Đám Mây Magellan Nhỏ, với bước chênh 4,65 cấp sao. Ông lấy môđun của Đám Mây là 17,55, theo điểm không của Shapley [@hubble1929m31, p. 123]. Môđun ngày nay của Đám Mây, ở $\qty{64}{kpc}$, là 19,03 [@mcconnachie2012]. Vậy 1,48 trong 2,27 cấp sao đến từ điểm không, và phần còn lại đến từ bước chênh.
:::

@fig:hub-distances đặt bốn giá trị cạnh nhau.

::: figure fig:hub-distances {fig=a1-11-andromeda-distance width=0.8}
Bốn khoảng cách đến Thiên hà Andromeda. Öpik năm 1922 dùng chuyển động quay và độ sáng của thiên hà [@opik1922]. Hubble năm 1929 dùng 40 sao Cepheid với điểm không của Shapley [@hubble1929m31, p. 123]. Chương này dùng sao Cepheid V1 và @eq:hub-period-luminosity (@ex:hub-andromeda-distance). Thanh cuối là giá trị trung bình ngày nay của nhiều phương pháp, kèm sai số [@mcconnachie2012].
:::

::: check chk:hub-cepheids
1. Vì sao Leavitt so sánh được độ trưng của các sao mà không cần biết khoảng cách đến chúng?
2. Hai sao Cepheid có chu kì 5 ngày và 50 ngày. Theo @eq:hub-period-luminosity, sao thứ hai sáng hơn bao nhiêu cấp sao?
3. Vì sao một sao Cepheid bán kính lớn đập nhịp chậm hơn một sao bán kính nhỏ?
4. Điểm không của định luật Leavitt là gì, và Gaia đo nó như thế nào?
:::
