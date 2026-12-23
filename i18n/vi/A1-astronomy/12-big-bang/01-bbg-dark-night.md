---
title: Vì sao đêm tối?
source: content/A1-astronomy/12-big-bang/01-bbg-dark-night.md
source_hash: 84f4afb5
translator: agent:m1ch08
reviewed_by: ""
---

Bóng tối của đêm trông như sự thật tẻ nhạt nhất của thiên văn học, nhưng nó đặt ra một giới hạn cho toàn bộ vũ trụ. Giả sử không gian kéo dài mãi, chứa đầy những ngôi sao đã luôn chiếu sáng. Khi đó cả bầu trời sẽ rực sáng. Nó không như vậy, và lí do là bằng chứng đầu tiên của chương này.

## Nghịch lí

Câu đố này đã cũ: năm 1610 Kepler dùng nó để lập luận rằng các ngôi sao không trải ra mãi. Halley và de Chéseaux bàn lại nó vào những năm 1700 [@harrison1987]. Nó mang tên Wilhelm Olbers, một bác sĩ và nhà thiên văn ở Bremen, người viết về nó năm 1823 [@olbers1823].

Lập luận dựa trên bốn giả thiết. Không gian không có tận cùng, và các ngôi sao lấp đầy nó một cách đều đặn tính trung bình, như cây cối lấp đầy một khu rừng. Các ngôi sao đã chiếu sáng từ muôn đời, và tính trung bình chúng đứng yên. Giờ hãy nhìn theo một hướng bất kì. Đường ngắm của bạn đi mãi cho đến khi gặp bề mặt của một ngôi sao. Trong một khu rừng cũng vậy, mọi đường ngắm đều dừng trên một thân cây (@fig:bbg-forest). Vậy mọi điểm trên bầu trời đều trông như bề mặt của một ngôi sao. Bầu trời đêm lẽ ra phải sáng như bề mặt Mặt Trời. Sự xung đột giữa một lập luận đơn giản và bầu trời tối ấy là **nghịch lí Olbers**.

::: figure fig:bbg-forest {fig=a1-12-forest width=0.8}
Một khu rừng nhìn từ trên xuống, các thân cây đặt ngẫu nhiên. Mọi đường ngắm từ tâm đều kết thúc ở một thân cây, phần lớn trong vòng vài mét. Khoảng cách trung bình tới thân cây đầu tiên, ở đây khoảng $\qty{3}{m}$, do số thân cây và độ dày của chúng quyết định.
:::

Sáng đến mức nào? Mặt Trời chiếm $\qty{6.8e-5}{sr}$ của bầu trời, còn cả bầu trời là $4\pi = \qty{12.6}{sr}$. Một bầu trời phủ kín mặt trời sẽ gửi đến ta ánh sáng gấp khoảng 185 000 lần ánh sáng Mặt Trời, từ mọi phía cùng lúc. Trái Đất sẽ nóng lên cho đến khi nó rực sáng, nóng như bề mặt Mặt Trời.

## Tổng của các lớp vỏ

Olbers lập luận bằng con số, bằng cách cắt không gian thành những lớp vỏ mỏng quanh ta. Lấy một lớp vỏ bán kính $r$ và bề dày $\Delta r$, như ở @fig:bbg-olbers-shells. Nếu mỗi đơn vị thể tích chứa $n$ ngôi sao, lớp vỏ chứa $n \cdot 4\pi r^2 \Delta r$ ngôi sao. Theo @eq:tel-inverse-square, mỗi ngôi sao có độ trưng $L$ gửi đến ta thông lượng $L/(4\pi r^2)$. Vậy cả lớp vỏ gửi đến
$$ F_\mathrm{shell} = n \cdot 4\pi r^2 \Delta r \cdot \frac{L}{4\pi r^2} = n L\, \Delta r . $$ {#eq:bbg-shell-flux}
Bán kính đã biến mất. Một lớp vỏ ở xa chứa nhiều sao hơn, theo $r^2$, và mỗi ngôi sao trông mờ hơn, theo $1/r^2$. Hai điều bù trừ nhau, nên lớp vỏ nào cũng cho cùng một thông lượng.

::: figure fig:bbg-olbers-shells {fig=a1-12-olbers-shells width=0.8}
Hai lớp vỏ sao cùng độ dày bao quanh chúng ta. Lớp vỏ ở $2r$ có số sao gấp 4, mỗi sao chỉ sáng bằng một phần tư. Vậy mọi lớp vỏ gửi tới ta cùng một lượng ánh sáng, và với vô số lớp vỏ thì ánh sáng của bầu trời không có giới hạn. Không theo tỉ lệ.
:::

Cộng các lớp vỏ đến bán kính $R$, ta được thông lượng $n L R$, tăng không giới hạn khi $R$ tăng. Điều đó không thể đúng, vì các ngôi sao gần che các ngôi sao xa. Một ngôi sao bán kính $R_\star$ chắn diện tích $\sigma = \pi R_\star^2$ của đường ngắm. Khi đó trung bình một đường ngắm đi được một quãng
$$ \lambda = \frac{1}{n \sigma} $$ {#eq:bbg-mean-free-path}
trước khi gặp một ngôi sao. Đây là quãng đường tự do trung bình, cùng đại lượng như của một phân tử trong chất khí. Đến khoảng cách $R$ nhỏ hơn nhiều so với $\lambda$, các ngôi sao chỉ phủ phần $f = R/\lambda$ của bầu trời. Tổng của các lớp vỏ ngừng tăng khi $R$ vượt quá $\lambda$, lúc cả bầu trời đã bị phủ kín. @fig:bbg-olbers-sum cho thấy thông lượng tăng rồi chững lại.

::: figure fig:bbg-olbers-sum {fig=a1-12-olbers-sum width=0.8 interactive=bbg-olbers}
(a) Ánh sáng của bầu trời khi cộng thêm các lớp vỏ sao tới khoảng cách $R$, tính theo độ sáng $B_\odot$ của bề mặt Mặt Trời. Có một ngôi sao giống Mặt Trời trong mỗi khối lập phương cạnh $\qty{4000}{ly}$. Trong một vũ trụ vô tận, không đổi, nó tăng không giới hạn (nét đứt). Trong một vũ trụ 13,8 tỉ năm tuổi, tổng dừng ở $\qty{13.8e9}{ly}$ (nét liền). (b) Phần bầu trời bị sao che theo tuổi $t$, $f = 1 - e^{-t/t_\text{phủ}}$ với $t_\text{phủ} = \qty{3.8e24}{yr}$. Ngày nay $f = 3.7 \times 10^{-15}$. Trong bản động, bạn đặt tuổi của vũ trụ đầy sao. Bạn xem một mảnh trời kín dần các đĩa sao và đọc $f$ cùng ánh sáng của bầu trời.
:::

::: example ex:bbg-covered (Bầu trời bị phủ kín)
Hãy rải các ngôi sao của mọi thiên hà đều khắp không gian. Lấy trung bình thô là một ngôi sao giống Mặt Trời trong mỗi hình lập phương cạnh $\qty{4000}{ly}$. Giả sử các ngôi sao đã chiếu sáng trong 10 tỉ năm. Chúng phủ bao nhiêu phần của bầu trời?

Mật độ là $n = 1/(\qty{4000}{ly})^3 = \qty{1.56e-11}{ly^{-3}}$. Mặt Trời có bán kính $\qty{6.96e8}{m} = \qty{7.36e-8}{ly}$, nên $\sigma = \pi R_\star^2 = \qty{1.70e-14}{ly^2}$. Theo @eq:bbg-mean-free-path,
$$ \lambda = \frac{1}{n \sigma} = \frac{1}{\qty{1.56e-11}{ly^{-3}} \times \qty{1.70e-14}{ly^2}} = \qty{3.8e24}{ly} . $$
Trong 10 tỉ năm, ánh sáng chỉ có thể đến với ta từ xa nhất $\qty{1.0e10}{ly}$. Vậy các ngôi sao phủ phần
$$ f = \frac{R}{\lambda} = \frac{\qty{1.0e10}{ly}}{\qty{3.8e24}{ly}} = 2.6 \times 10^{-15} $$
của bầu trời. Để phủ kín nó, ánh sáng phải đến từ xa gấp 400 triệu triệu lần quãng đường mà nó đã có thời gian đi.
:::

## Lối thoát

Olbers nghĩ rằng khí loãng giữa các ngôi sao hấp thụ ánh sáng ở xa. Điều đó không thể được, vì khí hấp thụ ánh sáng sao sẽ nóng lên cho đến khi nó phát ra bằng lượng nó nhận vào. Qua thời gian vô tận, khí sẽ sáng như các ngôi sao [@harrison1987].

Lối thoát được một nhà thơ nhìn ra trước tiên, Edgar Allan Poe, năm 1848. Ông viết rằng những khoảng tối trên trời đến từ một nền ở xa đến mức "chưa có tia sáng nào từ nó kịp đến với chúng ta" [@poe1848]. Chính Poe không tin điều đó, nhưng ông đã tìm ra lời giải. Ánh sáng đi với tốc độ hữu hạn, và các ngôi sao chưa chiếu sáng từ muôn đời.

Năm 1901 Lord Kelvin làm phép tính với những con số thật [@kelvin1901b]. Ông lấy một số hữu hạn ngôi sao, mỗi ngôi sao chiếu sáng trong một thời gian hữu hạn. Ông thấy rằng chúng chỉ phủ một phần rất nhỏ của bầu trời, như ở @ex:bbg-covered. Những ngôi sao có thể lấp các khoảng trống ở xa đến mức ánh sáng của chúng chưa đến được với ta. Nhìn theo cách này, bầu trời tối nói rằng vũ trụ có tuổi hữu hạn. Ngay cả những ngôi sao sống lâu cũng không lấp được các khoảng trống. Một ngôi sao như Mặt Trời chiếu sáng khoảng 10 tỉ năm, trong khi ánh sáng cần $\qty{3.8e24}{yr}$ để đi hết quãng $\lambda$.

Sự giãn nở của vũ trụ, mà @sec:bbg-expansion mô tả, làm ánh sáng ở xa mờ thêm một chút. Dịch chuyển đỏ của nó lấy bớt năng lượng của mỗi photon. Nhưng tuổi quan trọng hơn sự giãn nở: không có dịch chuyển đỏ, bầu trời vẫn tối [@harrison1987].

## Bầu trời tối như một thí nghiệm

Bạn có thể tham gia lập luận này. Vào một đêm quang không trăng, xa thành phố, hãy để mắt quen với bóng tối trong hai mươi phút. Ngay cả khi đó, bầu trời giữa các ngôi sao cũng không đen hẳn. Một chút ánh sáng mờ đến từ chính không khí, từ bụi trong hệ Mặt Trời và từ những ngôi sao quá mờ để thấy từng ngôi một. Nhưng nó tối hơn rất nhiều so với 185 000 mặt trời. Bóng tối ấy là một phép đo, và nó nói rằng vũ trụ chưa chiếu sáng từ muôn đời.

Còn một ánh sáng mờ khác mà mắt bạn không thấy được. Một chiếc ti vi analog đời cũ, dò giữa hai kênh, hiện ra một màn tuyết gồm những chấm nhấp nháy. Phần lớn màn tuyết ấy là nhiễu từ chính chiếc máy và từ mặt đất và không khí ấm. Chưa đến một phần trăm của nó là nhiễu vô tuyến từ cả bầu trời. Đó là ánh sáng của vũ trụ sơ khai, mà @sec:bbg-cmb tìm thấy.

::: check chk:bbg-dark-night
1. Liệt kê bốn giả thiết của nghịch lí Olbers. Câu trả lời hiện đại bỏ giả thiết nào?
2. Lớp vỏ A có bán kính $\qty{100}{ly}$ và lớp vỏ B có bán kính $\qty{1000}{ly}$, với cùng bề dày. B chứa nhiều sao gấp bao nhiêu lần, và thông lượng của nó so với của A thế nào?
3. Ở @ex:bbg-covered, giả sử các ngôi sao dày đặc gấp 8 lần. Chúng sẽ phủ bao nhiêu phần của bầu trời?
4. Vì sao bụi giữa các ngôi sao không thể giữ cho bầu trời tối mãi?
:::
