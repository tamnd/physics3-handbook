---
title: "Thực hành: các âm bồi của một chiếc trống thật"
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/07-bsl-drum-lab.md
source_hash: "48eeaa43"
translator: agent
reviewed_by: ""
---

Điện thoại có thể nghe ra từng mode của @sec:bsl-drum. Micrô của nó ghi âm thanh của một cú gõ, và một ứng dụng phổ tách âm ấy thành các đỉnh. Các đỉnh của một chiếc trống thật phải đứng theo tỉ số $1{,}593$, $2{,}136$ và $2{,}295$ so với đỉnh thấp nhất. Chỗ gõ phải bật một số đỉnh lên và tắt một số khác đi. Bài thực hành này kiểm tra cả hai điều.

## Đo gì

Trống khung hợp nhất với bài này. Nó chỉ có một mặt trống căng trên một vành nông, không có nồi phía sau. Da của nó dày, nên nặng hơn hẳn lớp không khí mà nó đẩy. Vì thế các mode của nó nằm gần các mode của mặt trống lí tưởng hơn so với trống định âm. Trống tay, trống tom đã tháo mặt dưới, hay trống snare đã gạt dây snare ra cũng dùng được.

Quy tắc gõ của @eq:bsl-strike cho ta kế hoạch. Gõ tại tâm C chỉ nuôi các mode có $n = 0$. Gõ tại H, ở nửa đường ra vành, nuôi mọi mode, nhưng $(0, 2)$ chỉ ngân yếu, vì đường tròn nút của nó ở $0{,}436\,a$ đi qua gần đó. Một đầu ngón tay đặt nhẹ lên tâm làm tắt các mode có $n = 0$, vốn chuyển động ở đó. Nó để yên các mode có $n \ge 1$, vốn đứng yên ở đó. Vậy ba cú gõ chia các đỉnh thành hai họ (@fig:bsl-lab-expect).

Không được đặt điện thoại phía trên tâm. Ở một mode có $n \ge 1$, phần mặt trống đi lên bằng phần đi xuống, ở hai bên mỗi đường kính nút. Ngay phía trên tâm, âm từ hai bên tới cùng lúc và triệt tiêu nhau. Lệch sang bên, phía trên vành, nửa gần hơn thắng, và ta nghe được mode ấy (@fig:bsl-lab-setup).

::: figure fig:bsl-lab-setup {fig=f4-10-lab-setup width=1}
Cách bố trí bài thực hành. (a) Trống nhìn từ trên xuống, với các điểm gõ C ở tâm và H ở nửa đường ra vành. Đầu ngón tay F đặt ở tâm cho cú gõ thứ ba. Điện thoại đặt phía trên vành, lệch sang một bên. (b) Nhìn từ bên cạnh: trống nằm trên một chiếc khăn gấp, và điện thoại được giữ cao chừng \qty{20}{cm} trên vành. Ngay phía trên tâm (nét đứt), hai nửa của một mode có $n \ge 1$ triệt tiêu nhau.
:::

## Bài thực hành

::: lab lab:bsl-drum (Các âm bồi của một mặt trống) {kind=home kit=phone}
*Mục tiêu.* Tìm tần số của các mode đầu của một mặt trống. Chia chúng thành các mode có $n = 0$ và $n \ge 1$ theo chỗ gõ và chỗ chạm lên mặt trống. So sánh tỉ số của chúng với mặt trống lí tưởng của @eq:bsl-drum-modes.

*Dụng cụ.* Một chiếc trống có một mặt: trống khung, trống tay, trống tom đã tháo mặt dưới, hoặc trống snare đã gạt dây snare. Một chiếc đũa hoặc bút chì để gõ. Một điện thoại có phyphox [@staacks2018] hoặc ứng dụng khác hiện phổ của âm thanh và cho đọc tần số của từng đỉnh. Một thước dây, một chiếc khăn gấp và một căn phòng yên tĩnh.

*Lắp đặt.* Đo đường kính mặt trống bên trong vành. Dán một mẩu băng dính nhỏ để đánh dấu C ở tâm, và một mẩu nữa đánh dấu H ở nửa đường ra vành. Đặt trống nằm phẳng trên khăn, để mặt bàn không ngân theo. Cầm hoặc kê điện thoại cao chừng \qty{20}{cm} trên vành, micrô hướng vào mặt trống nhưng không ở phía trên tâm. Chỉnh ứng dụng để ghi khoảng một giây sau cú gõ, với bước tần số mịn nhất mà nó có.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn. Trong sáu mode của @fig:bsl-opening, bạn sẽ thấy những mode nào sau một cú gõ tại C, và những mode nào sau một cú gõ tại H?
2. Gõ C một lần, thật gọn, và để đũa nảy lên. Ghi tần số của từng đỉnh rõ. Lặp lại thêm hai lần, và giữ những đỉnh lần nào cũng xuất hiện.
3. Gõ H theo cùng cách, ba lần, và ghi các đỉnh.
4. Đặt nhẹ một đầu ngón tay lên C, rồi gõ H. Ghi những đỉnh nào mất đi và những đỉnh nào còn lại.
5. Nếu trống có ốc chỉnh âm, lần lượt gõ cạnh từng ốc, cách vành vào trong chừng \qty{3}{cm}, và lắng nghe. Nếu cao độ khác nhau giữa các ốc, lực căng không đều. Hãy ghi lại điều đó; bài thực hành vẫn làm được mà không cần chỉnh lại.
6. Gọi đỉnh thấp nhất ngân lên sau cú gõ tại C là $f_{0,1}$. Chia các đỉnh khác cho nó, và ghép chúng với các tỉ số của @fig:bsl-opening. Với các mode có $n \ge 1$, chia thêm cho mode thấp nhất trong số đó, $f_{1,1}$.

::: safety
Gõ nhẹ tay, và giữ điện thoại xa mặt trống, để không cái nào bị đánh trúng.
:::
:::

## Kết quả dự kiến

Trang này không có bộ dữ liệu đo. Các dự đoán cho mặt trống lí tưởng nằm trong @fig:bsl-lab-expect. Cú gõ tại C cho $(0, 1)$, rồi $(0, 2)$ ở $2{,}295$ lần tần số ấy, và $(0, 3)$ ở $3{,}598$. Cú gõ tại H thêm $(1, 1)$ ở $1{,}593$, $(2, 1)$ ở $2{,}136$, $(3, 1)$ ở $2{,}653$, và nhiều mode nữa. Đầu ngón tay ở C xóa nhóm thứ nhất và giữ nhóm thứ hai. Cú gõ lí tưởng nuôi mạnh các mode cao. Chiếc đũa thật chạm mặt trống chừng một mili giây. Vì thế các đỉnh trên khoảng một kilôhéc yếu hơn mức hình vẽ cho thấy, như ở @sec:bsl-drum.

::: figure fig:bsl-lab-expect {fig=f4-10-lab-expect width=1}
Phổ mà một mặt trống lí tưởng dự đoán cho ba cú gõ của bài thực hành, theo @eq:bsl-strike. Trục đứng là năng lượng của mười mode đầu chia cho năng lượng của $(0, 1)$, trục ngang là tần số chia cho $f_{0,1}$. (a) Gõ tại C: chỉ có $(0, 1)$, $(0, 2)$ và $(0, 3)$. (b) Gõ tại H: cả mười mode, với $(0, 2)$ ở mức $0{,}15$. (c) Gõ tại H với đầu ngón tay ở C: các mode có $n = 0$ mất đi (vòng tròn rỗng).
:::

Hai điều có thể đẩy các đỉnh của trống thật lệch khỏi lí tưởng. Điều thứ nhất là không khí. Mặt trống đẩy không khí ở cả hai phía, và không khí ấy chuyển động theo, cộng thêm vào khối lượng của mặt trống.

Bao nhiêu không khí chuyển động theo? Sóng trên mặt trống chậm hơn hẳn âm thanh: trên một trống khung chúng chạy chừng \qty{60}{m/s}, còn âm thanh chạy \qty{343}{m/s}. Không khí không kịp tạo ra sóng của riêng nó, mà chỉ chảy qua chảy lại sát mặt trống, không bị nén. Dòng chảy như thế có một hàm thế, với độ dốc chính là vận tốc của không khí, và hàm thế ấy thỏa phương trình Laplace, giống nhiệt độ của tấm phẳng dừng ở @sec:sep-plate. Ở đó, một dạng $\sin(n\pi x/a)$ dọc cạnh nóng tắt dần vào trong tấm theo $e^{-n\pi y/a}$. Ở đây, một mode có số sóng $q = j_{n,k}/a$ trên mặt trống tắt dần vào không khí theo $e^{-qh}$, với $h$ là độ cao tính từ mặt trống. (Số $q$ này chính là $k$ của @sec:bsl-drum, đổi tên để khỏi lẫn với chữ $k$ đếm số đường tròn của một mode.) Vậy lớp không khí chuyển động theo dày chừng $1/q$. Lớp ở mỗi phía thêm chừng $\rho_\mathrm{air}/q$ vào mỗi mét vuông mặt trống, và hai phía cộng lại thêm
$$ \sigma_\mathrm{air} \approx \frac{2\rho_\mathrm{air}}{q} = \frac{2\rho_\mathrm{air}a}{j_{n,k}} . $$ {#eq:bsl-air-load}
Các mode có sóng dài có $q$ nhỏ và kéo theo nhiều không khí nhất, nên tần số của chúng giảm nhiều nhất. Mode $(0, 1)$ cũng là mode phát năng lượng thành âm thanh nhanh nhất, nên đỉnh của nó thấp và rộng. Vì lí do đó, hãy so các mode có $n \ge 1$ với nhau. Mặt trống lí tưởng đặt $(1, 1)$, $(2, 1)$, $(3, 1)$ và $(4, 1)$ ở $1 : 1{,}340 : 1{,}665 : 1{,}980$. Xét một trống định âm \qty{66}{cm}, chịu tải của không khí trong nồi và trong phòng. Tỉ số đo được từ $(1, 1)$ tới $(5, 1)$ là $1 : 1{,}50 : 1{,}98 : 2{,}44 : 2{,}91$, gần một dãy điều hòa [@scott2022]. Với trống khung, tải của @eq:bsl-air-load cho ta một ước tính. Lấy một mặt trống rộng \qty{40}{cm} bằng da dê dày chừng nửa milimét, với $\sigma = \qty{0.50}{kg/m^2}$, và $\rho_\mathrm{air} = \qty{1.2}{kg/m^3}$. Mode $(1, 1)$ có $q = 3{,}832/(\qty{0.20}{m}) = \qty{19.2}{m^{-1}}$, nên không khí thêm $\qty{0.125}{kg/m^2}$, bằng một phần tư lớp da. Mode $(5, 1)$ có sóng ngắn hơn, và không khí chỉ thêm $\qty{0.055}{kg/m^2}$. Tần số tỉ lệ với $j_{n,k}/\sqrt{\sigma + \sigma_\mathrm{air}}$, nên các mode $(1, 1)$ tới $(5, 1)$ rơi vào khoảng $1 : 1{,}38 : 1{,}74 : 2{,}09 : 2{,}43$. Đây là ước tính, không phải số đo, nhưng nó cho biết nên chờ đợi gì: cao hơn lí tưởng vài phần trăm, và còn xa trống định âm (@fig:bsl-lab-ratios). Da mỏng hơn thì nhẹ hơn so với lớp không khí của nó, và các tỉ số của nó còn lên cao hơn nữa.

::: figure fig:bsl-lab-ratios {fig=f4-10-lab-ratios width=1}
Các mode $(1, 1)$ tới $(5, 1)$ chia cho tần số của $(1, 1)$. Hàng trên cùng: mặt trống lí tưởng, $1$, $1{,}340$, $1{,}665$, $1{,}980$ và $2{,}289$ (vòng tròn rỗng). Hàng thứ hai: một trống khung rộng \qty{40}{cm} với lớp da \qty{0.50}{kg/m^2}, ước tính từ tải không khí của @eq:bsl-air-load, $1$, $1{,}38$, $1{,}74$, $2{,}09$ và $2{,}43$ (chấm xám). Hàng thứ ba: một trống định âm rộng \qty{66}{cm}, đo được, $1$, $1{,}50$, $1{,}98$, $2{,}44$ và $2{,}91$ (chấm màu nhấn) [@scott2022]. Hàng dưới cùng: các tỉ số điều hòa $1$, $1{,}5$, $2$, $2{,}5$ và $3$ (vạch xám). Không khí kéo cả hai chiếc trống thật lên khỏi lí tưởng, và nồi của trống định âm kéo nó lên tận các tỉ số điều hòa.
:::

Điều thứ hai là lực căng. Không mặt trống nào được kéo đều tuyệt đối. Trên trống có ốc chỉnh âm, mặt trống được kéo tại sáu tới mười điểm quanh vành. Khi đó cặp mode $\cos n\varphi$ và $\sin n\varphi$, vốn chung một tần số trên mặt trống căng đều, tách thành hai đỉnh cách nhau vài héc. Cú gõ tại H khi ấy cho một đỉnh kép, hoặc một đỉnh bị phách, to lên nhỏ đi vài lần mỗi giây. Quả bóng rổ của @ex:bsl-basketball cho thấy cùng sự tách ấy vì cùng lí do: một hình hơi méo.

## Bài thực hành cho thấy gì

Các tỉ số kiểm tra hình dạng của các mode, không phải cỡ của chúng. Với mặt trống lí tưởng, chúng không cần lực căng, khối lượng mặt trống hay cả bán kính của nó, vì tất cả đều triệt tiêu trong $f_{n,k}/f_{0,1}$. Không khí đưa khối lượng và bán kính trở lại, nhưng chỉ vài phần trăm: tải $2\rho_\mathrm{air}a/j_{n,k}$ của nó lớn lên theo bán kính, và ít quan trọng hơn trên một lớp da nặng hơn. Bán kính còn có mặt nếu bạn đi tiếp để tìm tốc độ sóng trên mặt trống, $c = 2\pi af_{0,1}/2{,}405$. Khi đó con số ấy dựa vào $(0, 1)$, mode bị không khí làm lệch nhiều nhất, nên nó ra thấp.

Cú chạm và chỗ gõ kiểm tra trực tiếp hình dạng. Một mode còn ngân sau khi đầu ngón tay chạm tâm phải có một đường nút qua tâm, nên $n \ge 1$. Một đỉnh mạnh sau cú gõ tại C và yếu sau cú gõ tại H có một đường tròn nút gần H, như $(0, 2)$. Bằng cách ấy, một điện thoại và một chiếc đũa gọi tên được các mode, mà không cần một hình ảnh nào của mặt trống.

::: check chk:bsl-drum-lab
1. Một trống khung cho các đỉnh \qty{142}{Hz} và \qty{350}{Hz} sau cú gõ tại tâm. Chúng có tỉ số bao nhiêu, và đó là những mode nào?
2. Vì sao đầu ngón tay ở tâm không làm tắt mode $(1, 1)$?
3. Vì sao không được cầm điện thoại ngay phía trên tâm mặt trống?
:::
