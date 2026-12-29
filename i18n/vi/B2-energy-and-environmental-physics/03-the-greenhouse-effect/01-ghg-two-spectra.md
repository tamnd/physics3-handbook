---
title: Hai phổ
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/01-ghg-two-spectra.md
source_hash: "047350b4"
translator: agent
reviewed_by: ""
---

Trái Đất nhận năng lượng dưới dạng ánh nắng và mất năng lượng dưới dạng hồng ngoại (@sec:ebl-balance). Chương 2 chỉ đếm công suất của mỗi dòng, còn mục này xem xét phổ của chúng, tức công suất ở từng bước sóng. Hai phổ gần như không chồng lên nhau, nhờ vậy khí quyển có thể đối xử với chúng theo những cách khác nhau.

## Mỗi phổ có đỉnh ở đâu

Mọi vật đều phát ra bức xạ nhiệt (T1, @def:htr-radiation). Một vật đen ở nhiệt độ $T$ phát ra một phổ có hình dạng cố định, cho bởi định luật Planck, được trình bày đầy đủ trong Q1 (@law:bbr-planck). Định luật Wien cho bước sóng tại đó phổ này đạt đỉnh (Q1, @law:bbr-wien),
$$ \lambda_\text{max} = \frac{b}{T} , \qquad b = \qty{2.898e-3}{m.K} . $$ {#eq:ghg-wien}
Vật càng nóng thì đỉnh phổ càng ở bước sóng ngắn. Trên một trục bước sóng chia theo thang lôgarit, hình dạng của phổ không đổi theo $T$; nó chỉ trượt dọc trục và cao lên. Trên một trục chia đều, đường cong còn bị giãn ra.

Bề mặt Mặt Trời bức xạ gần giống một vật đen ở $\qty{5772}{K}$ (Q1, @ex:bbr-sun-temperature). Trái Đất gửi hồng ngoại ra vũ trụ như một vật đen ở nhiệt độ phát xạ của nó, $T_\mathrm{e} = \qty{255.4}{K}$ (@eq:ebl-te). Hai nhiệt độ này chênh nhau 22,6 lần, nên theo @eq:ghg-wien hai đỉnh phổ cũng chênh nhau đúng bấy nhiêu lần.

::: example ex:ghg-peaks (Đỉnh phổ của Mặt Trời và của Trái Đất)
Tìm bước sóng ở đỉnh phổ của một vật đen ở $\qty{5772}{K}$, ở $\qty{255.4}{K}$ và ở $\qty{288}{K}$. Tìm cả tỉ số công suất mà mỗi mét vuông của hai vật đầu phát ra.

*Ước lượng.* Mặt Trời nóng hơn Trái Đất khoảng 20 lần, nên bước sóng ở đỉnh phổ của nó bằng khoảng 1/20. Công suất tỉ lệ với $T^4$, nên tỉ số vào khoảng $20^4 = 160\,000$.

*Lời giải.* Theo @eq:ghg-wien,
$$ \lambda_\text{max} = \frac{\qty{2.898e-3}{m.K}}{\qty{5772}{K}} = \qty{0.502}{µm} , \qquad \lambda_\text{max} = \frac{\qty{2.898e-3}{m.K}}{\qty{255.4}{K}} = \qty{11.35}{µm} . $$
Ở $\qty{288}{K}$ đỉnh phổ nằm ở $\qty{10.06}{µm}$. Tỉ số công suất trên mỗi mét vuông là $(5772/255{,}4)^4 = 22{,}60^4 = 2{,}61 \times 10^{5}$.

*Kiểm tra.* Mặt Trời có đỉnh phổ ở vùng xanh lục của ánh sáng nhìn thấy, vùng trải từ khoảng $\qty{0.4}{µm}$ đến $\qty{0.7}{µm}$. Trái Đất có đỉnh phổ trong vùng hồng ngoại nhiệt, nơi nhiệt kế hồng ngoại hoạt động.
:::

## Hai đường cong đặt cạnh nhau

@fig:ghg-two-spectra vẽ hai phổ Planck trên cùng một trục. Một mét vuông của Mặt Trời phát ra công suất gấp $2{,}61 \times 10^{5}$ lần một mét vuông của Trái Đất, nên hình vẽ chia cả hai cho đỉnh của chúng để đưa về cùng một đỉnh. Trục bước sóng chia theo thang lôgarit, vì hai đỉnh cách nhau 22,6 lần.

::: figure fig:ghg-two-spectra {fig=b2-03-two-spectra width=1}
Phổ của các vật đen ở $\qty{5772}{K}$, giống Mặt Trời, và ở $\qty{255.4}{K}$, nhiệt độ phát xạ của Trái Đất. Mỗi phổ được chia cho đỉnh của nó để có đỉnh bằng 1. Trục bước sóng chia theo thang lôgarit. Hai đỉnh nằm ở $\qty{0.502}{µm}$ và $\qty{11.35}{µm}$. Đường đứt nét ở $\qty{4}{µm}$ tách hai phổ. 99,0 phần trăm công suất của đường thứ nhất nằm bên trái nó, và 99,96 phần trăm của đường thứ hai nằm bên phải.
:::

Hai đường cong hầu như không chạm nhau, như tích phân của mỗi đường cong Planck ở hai phía của $\qty{4}{µm}$ cho thấy. Một vật đen ở $\qty{5772}{K}$ phát 99,0 phần trăm công suất của nó ở các bước sóng ngắn hơn. Một vật đen ở $\qty{255.4}{K}$ phát 99,96 phần trăm ở các bước sóng dài hơn, và ở $\qty{288}{K}$ tỉ lệ này là 99,86 phần trăm. Vì thế ta có thể nói tới hai dòng riêng biệt: ánh nắng *sóng ngắn* dưới $\qty{4}{µm}$, và hồng ngoại *sóng dài* trên mức đó. Khi ấy một chất khí có thể đối xử với hai dòng theo những cách khác nhau, vì chúng nằm ở các bước sóng khác nhau.

Gần một phần ba hồng ngoại của một vật đen ở nhiệt độ của Trái Đất rơi vào khoảng từ $\qty{8}{µm}$ đến $\qty{13}{µm}$. Tỉ lệ này là 27,1 phần trăm ở $\qty{255.4}{K}$ và 31,2 phần trăm ở $\qty{288}{K}$. Mục 3 cho thấy khí quyển để phần lớn dải này đi thẳng ra vũ trụ, vì thế A1 gọi nó là cửa sổ khí quyển.

## Trong suốt với ánh nắng

Khí quyển cho bao nhiêu ánh nắng đi qua? @fig:ghg-sunlight-air cho thấy phổ của ánh nắng phía trên khí quyển và ở mặt đất. Cả hai lấy từ một bảng chuẩn của ngành điện mặt trời, tính cho bầu trời quang với một lượng hơi nước và ôzôn chuẩn [@astm2003].

::: figure fig:ghg-sunlight-air {fig=b2-03-sunlight-air width=1}
Phổ của ánh nắng phía trên khí quyển (đường trên) và ở mặt đất (đường dưới), theo bảng chuẩn ASTM G173 [@astm2003]. Ở mặt đất, Mặt Trời chiếu qua một lượng không khí gấp 1,5 lần lượng không khí ngay phía trên, xuống một mặt nghiêng $\qty{37}{°}$ hướng về phía nó. Ôzôn hấp thụ ánh sáng dưới $\qty{0.3}{µm}$. Ôxi hấp thụ một vạch hẹp ở $\qty{0.76}{µm}$. Chủ yếu là hơi nước hấp thụ các dải gần $\qty{0.93}{µm}$, $\qty{1.13}{µm}$, $\qty{1.37}{µm}$, $\qty{1.87}{µm}$ và $\qty{2.67}{µm}$.
:::

Từ $\qty{0.28}{µm}$ đến $\qty{4}{µm}$, đường cong phía trên khí quyển chứa $\qty{1347.9}{W/m^2}$, còn đường cong ở mặt đất chứa $\qty{1000.4}{W/m^2}$. Qua một bề dày không khí gấp 1,5 lần, 74 phần trăm ánh nắng tới được mặt đất. Một phần còn lại bị khí quyển gửi trở ra vũ trụ, và một phần bị hấp thụ trong đó.

Các chỗ trũng trên đường dưới cho thấy nơi các chất khí hấp thụ. Ở $\qty{1.37}{µm}$, $\qty{1.87}{µm}$ và $\qty{2.67}{µm}$, các chất khí, chủ yếu là hơi nước, hấp thụ ánh nắng gần như hết sạch. Các dải này nằm trong vùng hồng ngoại gần, nơi Mặt Trời chỉ gửi một phần nhỏ công suất của nó. Trong vùng nhìn thấy, nơi Mặt Trời sáng nhất, khí quyển gần như trong suốt.

Bản ghi CERES cho cùng bức tranh ấy đối với cả Trái Đất, lấy trung bình trong các năm 2001 đến 2022 (@sec:ebl-balance) [@loeb2018; @kato2018]. Trong $\qty{340.5}{W/m^2}$ tới đỉnh khí quyển, $\qty{99.0}{W/m^2}$ trở lại vũ trụ. Ở bề mặt, $\qty{187.3}{W/m^2}$ tới và $\qty{23.4}{W/m^2}$ bị phản xạ, nên bề mặt hấp thụ $\qty{163.9}{W/m^2}$. Khí quyển cùng mây của nó hấp thụ phần còn lại,
$$ \qty{340.5}{W/m^2} - \qty{99.0}{W/m^2} - \qty{163.9}{W/m^2} = \qty{77.6}{W/m^2} , $$
tức 22,8 phần trăm lượng ánh nắng tới. Mặt đất hấp thụ lượng ánh nắng gấp đôi khí quyển.

## Tối với hồng ngoại

Với hồng ngoại thì câu chuyện khác hẳn. Theo bản ghi CERES, bề mặt gửi lên $\qty{398.8}{W/m^2}$ hồng ngoại, vậy mà chỉ có $\qty{240.5}{W/m^2}$ rời khỏi đỉnh khí quyển [@kato2018]. Hơn nữa, khí quyển gửi xuống mặt đất $\qty{346.4}{W/m^2}$ hồng ngoại, tính trung bình cả ngày lẫn đêm.

Dòng đi xuống ấy cho ta biết một điều. Một vật hấp thụ tốt ở một bước sóng thì cũng phát xạ tốt ở bước sóng đó; đây là định luật Kirchhoff về bức xạ nhiệt (Q1, @law:bbr-kirchhoff). Do đó một chất khí để mọi hồng ngoại đi qua sẽ không phát ra chút hồng ngoại nào. Khí quyển gửi xuống lượng hồng ngoại gần bằng lượng mặt đất gửi lên, nên khí quyển phải hấp thụ phần lớn hồng ngoại của mặt đất.

Như vậy khí quyển phần lớn trong suốt đối với ánh nắng làm nóng mặt đất, và phần lớn tối đối với hồng ngoại mà nhờ đó mặt đất nguội đi. Hình mở đầu của Chương 2 cho thấy tất cả các dòng này (@fig:ebl-opening). Mục tiếp theo biến bức tranh ấy thành một mô hình và tìm nhiệt độ của mặt đất.

::: check chk:ghg-spectra
1. Một ngôi sao có nhiệt độ bề mặt $\qty{3000}{K}$. Phổ của nó có đỉnh ở đâu?
2. Mặt đất ở $\qty{288}{K}$ phát 99,86 phần trăm hồng ngoại của nó ở trên $\qty{4}{µm}$. Tỉ lệ nằm dưới mức đó là bao nhiêu?
3. Vì sao hồng ngoại đi xuống ở mặt đất cho thấy khí quyển hấp thụ hồng ngoại?
:::
