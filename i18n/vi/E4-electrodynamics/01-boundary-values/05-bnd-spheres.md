---
title: Quả cầu trong điện trường đều
source: content/E4-electrodynamics/01-boundary-values/05-bnd-spheres.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

F4 đã đặt một quả cầu kim loại vào điện trường đều và tìm thế của nó chỉ với một số hạng Legendre (@sec:lgd-spheres). Mục này coi kết quả đó là đã biết và hỏi xem nó cho ta biết điều gì. Quả cầu có một mômen lưỡng cực, do đó có một độ phân cực hoá, nên quả cầu là một mô hình của nguyên tử. Một nửa quả cầu đứng trên mặt phẳng nối đất là một chỗ lồi làm điện trường tăng gấp ba. Điện tích đặt thêm lên quả cầu làm dịch chuyển đường mà trên đó điện tích mặt đổi dấu. Trái Đất, cùng với lớp không khí dẫn điện ở trên cao, là một quả cầu tích điện khi trời quang.

## Nhắc lại quả cầu trong điện trường

Một quả cầu bán kính $a$, cô lập và trung hoà, nằm trong điện trường $E_0$ dọc theo trục $z$. Bên ngoài quả cầu, thế bằng
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta $$
(@eq:lgd-ball). Điện trường ở mặt cầu bằng $3E_0\cos\theta$, và điện tích trên mặt là $\sigma = 3\varepsilon_0E_0\cos\theta$ (@eq:lgd-ball-sigma). Ở hai cực, nơi điện trường đâm thẳng vào quả cầu, nó bằng $3E_0$. Trên đường xích đạo nó bằng không. F4 tìm ra kết quả này bằng cách chọn đúng một số hạng Legendre mà trường ở xa cho phép. Tính duy nhất bảo đảm rằng lựa chọn đó không sai: thế bằng không trên quả cầu, trở thành $-E_0z$ ở rất xa, và không cho quả cầu điện tích tổng nào, nên theo @thm:bnd-second đó là đáp số duy nhất. Với một quả cầu \qty{5}{cm} trong điện trường \qty{100}{V/m}, nửa dưới mang \qty{20.9}{pC} (@ex:lgd-ball).

## Quả cầu như một lưỡng cực: độ phân cực hoá

Số hạng thứ hai của thế là trường của một lưỡng cực đặt ở tâm, với mômen
$$ p = 4\pi\varepsilon_0a^3E_0 = \alpha E_0 , \qquad \alpha = 4\pi\varepsilon_0a^3 = 3\varepsilon_0\,\frac{4\pi a^3}{3} . $$ {#eq:bnd-polarizability}
Hệ số $\alpha$ biến một điện trường thành một lưỡng cực gọi là [độ phân cực hoá]{.idx}. Với quả cầu kim loại, nó bằng $3\varepsilon_0$ nhân với thể tích. Điện tích cảm ứng nằm trên mặt, nhưng nhìn từ bên ngoài, ở mọi khoảng cách, nó giống hệt một lưỡng cực có mômen như trên đặt ở tâm.

[Độ phân cực hoá của nguyên tử]{.idx key="polarizability" sub="of an atom"} cũng được viết theo cách ấy, bằng $4\pi\varepsilon_0$ nhân với một thể tích. Với hiđrô, thể tích đó là $4{,}5\,a_0^3 = \qty{0.667e-30}{m^3}$, trong đó $a_0$ là bán kính Bohr [@griffiths2017, Table 4.1]. Một quả cầu kim loại có cùng độ phân cực hoá sẽ có bán kính $4{,}5^{1/3}a_0 = \qty{0.087}{nm}$, cỡ 1,65 lần bán kính Bohr. Mô hình này thô, vì electron của nguyên tử là một đám mây chứ không phải điện tích tự do nằm trên một mặt. Dù vậy nó cho đúng cỡ độ lớn, và nó giải thích vì sao các nguyên tử lớn dễ bị phân cực: độ phân cực hoá của xesi gần gấp 90 lần của hiđrô. Chương 3 xây dựng sự phân cực của vật chất từ những lưỡng cực cảm ứng này.

## Một chỗ lồi trên mặt phẳng nối đất

Trong thế của quả cầu, mặt phẳng $\theta = 90°$ đi qua tâm có $V = 0$. Cắt không gian dọc theo mặt phẳng đó và giữ lại nửa trên. Phần còn lại là thế phía trên một mặt phẳng rộng nối đất, trên đó có một chỗ lồi hình bán cầu bán kính $a$, đặt trong điện trường $E_0$ vuông góc với mặt phẳng. Kiểm tra biên: mặt phẳng và chỗ lồi đều có $V = 0$, còn ở rất xa điện trường bằng $E_0$. Theo @thm:bnd-first không có gì khác thoả mãn. Vậy điện trường ở đỉnh của chỗ lồi bằng $3E_0$. Ở chân chỗ lồi điện trường bằng không, và dọc theo mặt phẳng nó tăng trở lại tới $E_0$ trong khoảng vài lần bán kính (@fig:bnd-boss (a)).

Thừa số 3 không phụ thuộc kích thước của chỗ lồi. Một giọt thiếc hàn trên tấm kim loại nối đất, một đầu đinh tán trên nóc ô tô, một chỗ ba via trên dây dẫn của đường dây tải điện đều làm điện trường ở đỉnh của chúng tăng gấp ba. Dây dẫn của đường dây tải điện được chọn cỡ sao cho điện trường ở mặt dây còn dưới ngưỡng phóng điện vầng quang, mà với dây mảnh thì ngưỡng này cao hơn mức \qty{3}{MV/m} của các điện cực phẳng (@exr:bnd-twin-spark). Một chỗ ba via làm điện trường ở đỉnh của nó tăng gấp ba và có thể gây phóng điện vầng quang ở nơi mà dây trơn nhẵn thì không. Các hình dài hơn và mảnh hơn còn làm điện trường tăng nhiều hơn, như @sec:bnd-cylinders sẽ tìm ra.

## Quả cầu tích điện trong điện trường

Cho quả cầu cô lập một điện tích $Q$. Cộng vào thế số hạng $Q/(4\pi\varepsilon_0r)$. Số hạng này không đổi trên quả cầu, nên quả cầu vẫn là một mặt đẳng thế, giờ ở thế $Q/(4\pi\varepsilon_0a)$. Nó tắt dần ở xa, nên ở đó điện trường vẫn bằng $E_0$, và nó mang điện tích $Q$. Theo @thm:bnd-second đây chính là thế cần tìm:
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta + \frac{Q}{4\pi\varepsilon_0r} , \qquad \sigma = 3\varepsilon_0E_0\cos\theta + \frac{Q}{4\pi a^2} . $$ {#eq:bnd-charged-ball}
Hai phần của điện tích cộng vào nhau. Trên quả cầu trung hoà, đường mà trên đó $\sigma$ đổi dấu là xích đạo. Một điện tích dương đẩy đường ấy về phía cực nơi điện trường đi vào quả cầu, tức là cực có $\sigma$ âm, tới góc thoả mãn
$$ \cos\theta_0 = -\frac{Q}{12\pi\varepsilon_0a^2E_0} . $$
Khi $Q$ đạt tới $12\pi\varepsilon_0a^2E_0$, đường ấy thu lại thành một điểm ở cực đó, và với điện tích lớn hơn, toàn bộ mặt cầu có cùng một dấu (@fig:bnd-boss (b)).

Lực tác dụng lên quả cầu bằng $QE_0$, như thể không có phần lưỡng cực. Một lưỡng cực trong điện trường đều không chịu lực tổng hợp nào, chỉ chịu một mômen lực, và ở đây ngay cả mômen lực cũng bằng không, vì $\mathbf{p}$ nằm dọc theo $\mathbf{E}_0$. @exr:bnd-charged-ball-force kiểm tra điều này từ lực kéo của điện trường lên từng phần của mặt cầu.

::: figure fig:bnd-boss {fig=e4-01-boss width=1}
Hai ứng dụng của quả cầu trong điện trường. (a) Một chỗ lồi hình bán cầu bán kính $a$ trên mặt phẳng nối đất, trong điện trường $E_0$ vuông góc với mặt phẳng: các đường sức (màu mực) dồn về đỉnh của chỗ lồi, nơi điện trường bằng $3E_0$, và các đường đẳng thế (màu xám) uốn cong phía trên nó; đây là nửa trên của @eq:lgd-ball. (b) Điện tích trên một quả cầu trong điện trường, $\sigma/\varepsilon_0E_0$ theo góc $\theta$ tính từ cực nơi điện trường đi ra khỏi quả cầu, với điện tích $Q = 0$, $Q = 4\pi\varepsilon_0a^2E_0$ và $Q = 12\pi\varepsilon_0a^2E_0$ (@eq:bnd-charged-ball). Các chấm đánh dấu chỗ $\sigma$ đổi dấu: ở $90°$, ở $109{,}5°$, và ở $180°$, nơi đường cong cuối cùng chỉ chạm vào không.
:::

## Trái Đất khi trời quang

Mặt đất là một vật dẫn, và lớp không khí ở trên cao cũng vậy. Tia vũ trụ, và lên cao hơn là ánh sáng tử ngoại của Mặt Trời, ion hoá không khí, nên độ dẫn điện của nó tăng theo độ cao. Trên khoảng \qty{60}{km}, không khí dẫn điện tốt đến mức gần như là một mặt đẳng thế. Ở xa các cơn dông, gần mặt biển có một điện trường cỡ \qty{130}{V/m} hướng xuống dưới. E1 đã tìm ra từ định luật Gauss rằng khi đó Trái Đất mang một điện tích âm cỡ \qty{6e5}{C} (@est:gau-earth-charge). Câu hỏi ở đây là miền ở giữa: Trái Đất và lớp không khí dẫn điện phía trên là hai vật dẫn đồng tâm, và lớp không khí giữa chúng là miền ta cần tìm thế.

::: example ex:bnd-earth (Điện tích của Trái Đất từ 130 V/m)
Điện trường khi trời quang ở mặt đất là $E_0 = \qty{130}{V/m}$, hướng xuống, và lớp không khí trên cao ở \qty{60}{km} có thế cỡ \qty{+250}{kV} [@rycroft2000]. Tìm điện tích của Trái Đất và điện tích trên mỗi mét vuông mặt đất. Nếu lớp không khí ở giữa không chứa điện tích thì lớp trên cao sẽ có thế bao nhiêu? Điện trường phải giảm theo độ cao thế nào để cho \qty{250}{kV}?

*Ước lượng.* Điện tích trên mặt đất là $\varepsilon_0E_0$, cỡ \qty{1}{nC} trên mỗi mét vuông, trải trên diện tích $5 \times 10^{14}$ mét vuông. Một điện trường đều kéo dài tới \qty{60}{km} sẽ cho vài megavôn.

*Lời giải.* Theo định luật Gauss, điện tích của Trái Đất là
$$ Q = -4\pi\varepsilon_0R^2E_0 = -(\qty{4516}{C} \text{ cho mỗi V/m}) \times \qty{130}{V/m} = \qty{-5.87e5}{C} , $$
với $R = \const[3]{R_E_mean}$, và mặt đất mang $\sigma = -\varepsilon_0E_0 = \qty{-1.15e-9}{C/m^2}$. Nếu không khí không chứa điện tích, phương trình Laplace giữa hai mặt cầu sẽ cho trường của một điện tích đặt ở tâm, $E \propto 1/r^2$, chỉ thay đổi 2 % trên \qty{60}{km}. Khi đó lớp trên cao sẽ có thế $E_0h = \qty{130}{V/m} \times \qty{60}{km} = \qty{7.8}{MV}$, gấp ba mươi lần giá trị đo được. Vậy điện trường phải giảm theo độ cao nhanh hơn nhiều. Một điện trường giảm theo $E_0e^{-z/H}$ cho thế ở trên cùng bằng $\int_0^\infty E_0e^{-z/H}\,\mathrm{d}z = E_0H$. Với $E_0H = \qty{250}{kV}$,
$$ H = \frac{\qty{250}{kV}}{\qty{130}{V/m}} = \qty{1.9}{km} . $$

*Kiểm tra.* Cứ lên cao \qty{1.9}{km} thì điện trường giảm còn $1/e$ giá trị của nó, nên gần như toàn bộ \qty{250}{kV} đạt được trong \qty{6}{km} thấp nhất. Mô hình này thô, vì lên cao hơn độ dẫn điện tăng chậm hơn, nhưng nó cho đúng cỡ. Độ cao đặc trưng nhỏ so với bán kính Trái Đất, nên hình ảnh mặt phẳng của E1 dùng được.
:::

Một điện trường giảm theo độ cao (@fig:bnd-earth) cần có điện tích trong không khí. Trong phương trình Poisson cho điện trường thẳng đứng, $\mathrm{d}E_z/\mathrm{d}z = \rho/\varepsilon_0$, với $E_z = -E_0e^{-z/H}$ là điện trường hướng xuống, mật độ điện tích bằng
$$ \rho(z) = \frac{\varepsilon_0E_0}{H}\,e^{-z/H} . $$ {#eq:bnd-air-charge}
Nó dương và nhỏ, \qty{6.0e-13}{C/m^3} ở mặt đất: trong mỗi xentimét khối, số ion dương chỉ nhiều hơn số ion âm cỡ bốn hạt. Cả cột không khí phía trên một mét vuông chứa $\varepsilon_0E_0$, bằng độ lớn điện tích trên mặt đất bên dưới nó. Nhìn từ rất cao, Trái Đất cùng lớp không khí của nó là trung hoà. Lớp không khí trên cao, ở \qty{250}{kV}, hầu như không mang phần điện tích cân bằng nào.

Vì sao điện trường giảm như vậy? Không khí khi trời quang mang một dòng điện nhỏ đi xuống mặt đất, cỡ \qty{2}{pA/m^2} [@rycroft2000]. Dòng này không đổi theo thời gian, nên ở mọi độ cao nó như nhau, $J = \sigma(z)E(z)$. Nơi không khí dẫn điện tốt hơn, điện trường yếu hơn. Điện trường hàm mũ là điện trường ứng với độ dẫn điện tăng theo $e^{z/H}$, một mô hình thô cho vài kilômét thấp nhất. Ở mặt đất,
$$ \sigma_\mathrm{air} = \frac{J}{E_0} = \frac{\qty{2e-12}{A/m^2}}{\qty{130}{V/m}} = \qty{1.5e-14}{S/m} , \qquad \tau = \frac{\varepsilon_0}{\sigma_\mathrm{air}} = \qty{580}{s} . $$
Thời gian $\tau$ là thời gian để điện tích của mặt đất rò qua không khí, cỡ mười phút. Trên toàn Trái Đất, dòng điện bằng $J \times 4\pi R^2 \approx \qty{1}{kA}$, ứng với công suất cỡ \qty{250}{MW}. Phải có cái gì đó liên tục nạp điện cho Trái Đất, nếu không thì điện trường khi trời quang sẽ mất trong vòng một giờ. Nguồn nạp ấy là các cơn dông. Lúc nào cũng có khoảng hai nghìn cơn dông đang hoạt động, và chúng cùng nhau đưa điện tích âm xuống mặt đất và điện tích dương lên lớp không khí dẫn điện. Trái Đất, không khí và các cơn dông tạo thành [mạch điện toàn cầu]{.idx}. Tỉ số $Q/V = \qty{5.87e5}{C}/\qty{250}{kV} = \qty{2.3}{F}$ là điện dung của một tụ điện cầu có khoảng cách giữa hai bản bằng $H$, tức là $4\pi\varepsilon_0R^2/H$, chứ không phải với khoảng cách \qty{60}{km}.

::: figure fig:bnd-earth {fig=e4-01-earth width=1}
Lớp không khí giữa mặt đất và lớp không khí dẫn điện trên cao khi trời quang, với điện trường $E_0 = \qty{130}{V/m}$ ở mặt đất và lớp trên cao ở \qty{250}{kV}. (a) Độ lớn của điện trường theo độ cao, với điện trường giảm theo $e^{-z/H}$, $H = \qty{1.9}{km}$ (màu mực), và mật độ điện tích của @eq:bnd-air-charge trên thang ở phía trên (màu nhấn). (b) Thế theo độ cao: nó tăng tới \qty{250}{kV} trong vài kilômét (màu mực). Một điện trường đều \qty{130}{V/m} (nét đứt) sẽ đạt \qty{250}{kV} ở độ cao \qty{1.9}{km} rồi tiếp tục tăng, tới \qty{7.8}{MV} ở \qty{60}{km}.
:::

## Đường cong theo giờ trong ngày

Các cơn dông không phân bố đều trong ngày. Phần lớn chúng nổ ra vào buổi chiều trên đất liền, mà đất liền chủ yếu nằm ở châu Mỹ, châu Phi và châu Á. Với thời gian rò mười phút, điện tích của Trái Đất bám theo các cơn dông từ giờ này sang giờ khác. Mặt đất dẫn điện tốt, lớp không khí trên cao cũng vậy, nên ở mọi nơi trời quang, điện trường tăng và giảm cùng một giờ quốc tế. Trên đất liền, bụi, khói và sương mù ở từng nơi che lấp điều này. Trên các đại dương, tàu nghiên cứu *Carnegie* đã đo được nó trong bốn chuyến đi biển từ 1915 đến 1929 [@harrison2020].

@fig:bnd-carnegie cho thấy hai bộ số đo của con tàu: các chuyến IV đến VI, từ 1915 đến 1921, và chuyến VII, năm 1928 và 1929. Hai đường cong được đo cách nhau nhiều năm, trên những tuyến đường khác nhau, bằng những dụng cụ khác nhau. Cả hai đều nhỏ nhất vào khoảng 3 giờ UT và lớn nhất vào khoảng 19 giờ UT, và cả hai đều dao động cỡ một phần ba giá trị trung bình. Đó là dấu hiệu của một mạch duy nhất cho cả Trái Đất. Giá trị trung bình của hai điện trường khác nhau, \qty{116}{V/m} so với \qty{132}{V/m}. Điện trường phía trên con tàu bị cột buồm và cánh buồm làm méo, và mỗi bộ số đo được hiệu chỉnh theo lần so sánh riêng của nó với số đo trên mặt đất bằng phẳng và trống trải. Theo định luật Gauss, mỗi giá trị điện trường là một giá trị điện tích của Trái Đất: trong một ngày của chuyến VII, điện tích của Trái Đất dao động từ \qty{5.0e5}{C} tới \qty{7.1e5}{C}.

::: figure fig:bnd-carnegie {fig=e4-01-carnegie width=0.9}
Điện trường khi trời quang trên các đại dương theo giờ quốc tế, lấy từ các hàm điều hoà khớp với số đo của tàu *Carnegie* [@harrison2020, Table 2]: các chuyến IV đến VI, 1915 đến 1921 (nét đứt), và chuyến VII, 1928 và 1929 (màu nhấn), với giá trị theo từng giờ của các hàm khớp là các chấm. Thang bên phải cho độ lớn điện tích của Trái Đất, $4\pi\varepsilon_0R^2E$, theo đơn vị $10^5$ C. Cả hai đường cong đều nhỏ nhất vào khoảng 3 h và lớn nhất vào khoảng 19 h UT.
:::

::: check chk:bnd-spheres
1. Một quả cầu kim loại bán kính \qty{1}{cm} nằm trong điện trường \qty{1}{kV/m}. Mômen lưỡng cực của nó bằng bao nhiêu?
2. Một chỗ lồi bán kính \qty{1}{mm} trên mặt phẳng nối đất hướng về phía một điện trường \qty{1}{MV/m}. Điện trường ở đỉnh của chỗ lồi bằng bao nhiêu, và nó có phụ thuộc bán kính không?
3. Một quả cầu bán kính $a$ phải mang điện tích bao nhiêu để trong điện trường $E_0$ điện tích mặt của nó có cùng một dấu ở mọi nơi?
4. Nếu giữa mặt đất và lớp không khí trên cao không có điện tích, điện trường ở độ cao \qty{10}{km} sẽ so với điện trường ở mặt đất thế nào?
:::
