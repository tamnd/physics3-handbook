---
title: Vùng biến dạng
source: content/B1-physics-of-everyday-things/12-safety/02-saf-crumple-zones.md
source_hash: "21296cdc"
translator: agent
reviewed_by: ""
---

Khi không dừng kịp, xe va chạm. Lấy chiếc xe ở đầu chương: một chiếc Toyota Camry nặng $\qty{1719}{kg}$ lao vào một bức tường cứng với tốc độ $\qty{57.09}{km/h}$, tức là $\qty{15.86}{m/s}$ [@nhtsa10146]. M1 đã theo dõi động năng $\qty{216}{kJ}$ của nó đi vào phần thép bị bẻ cong ở đầu xe (@lab:crash-pulse). Mục này hỏi người ngồi bên trong cảm thấy gì. Nó dùng cùng bộ dữ liệu ấy, và thêm một bộ dữ liệu thứ hai từ cùng lần thử: các hình nộm ở hàng ghế trước.

## Cùng một xung lượng, lực nhỏ hơn

Dù xe làm bằng gì, bức tường cũng phải dừng nó lại. Theo định lí biến thiên động lượng, @der:impulse-momentum của M1, xung lượng của bức tường lên xe bằng độ biến thiên động lượng của xe. Ở đây nó là $\qty{1719}{kg} \times \qty{15.86}{m/s} = \qty{27300}{N s}$, như nhau cho xe mềm và xe cứng. Xe mềm trải xung lượng này ra một khoảng thời gian dài hơn, nên lực trung bình nhỏ hơn.

Công cho cùng kết quả ấy, nhưng theo quãng đường. Coi khoang xe là một vật mang khối lượng $m$ của cả chiếc xe. Từ lúc chạm tường tới lúc dừng, khoang xe đi được quãng đường $d$. Trên quãng đường đó, phần đầu xe đang gập lại giữ nó lại với lực trung bình $\bar F$, nên thực hiện lên nó công $-\bar F d$. Theo định lí động năng, công này lấy đi toàn bộ động năng $\tfrac12 m v_0^2$. Phần đầu xe nhận năng lượng ấy dưới dạng công làm cong kim loại của nó. Bức tường cứng không thực hiện công, vì điểm nó chạm vào xe không dịch chuyển. Vậy lực trung bình là $\bar F = m v_0^2/(2d)$, và gia tốc hãm trung bình là
$$ \bar a = \frac{v_0^2}{2d} . $$ {#eq:saf-mean-decel}
Khối lượng lại triệt tiêu. Quãng đường tăng gấp đôi thì gia tốc hãm trung bình giảm một nửa. Các kĩ sư làm đầu xe sao cho $d$ dài nhất mà khoảng trống cho phép.

::: definition def:saf-crumple-zone (Vùng biến dạng)
**Vùng biến dạng** là một phần của xe, ở đầu hoặc ở đuôi, được chế tạo để gập lại theo một cách định sẵn khi va chạm. Các nếp gấp của nó nhận động năng của xe dưới dạng công làm cong kim loại, và kéo dài quãng đường mà khoang xe dừng lại.
:::

## Xung va chạm đo trong một lần thử thật

@fig:saf-crash-pulse cho gia tốc hãm của khoang xe Camry, là trung bình của bốn gia tốc kế đặt dưới hàng ghế sau. Hình (a) vẽ nó theo thời gian, như @fig:crash-pulse của M1. Hình (b) vẽ nó theo quãng đường khoang xe đi được sau khi chạm tường, lấy từ các tích phân của @fig:crash-v-and-x. Khoang xe đi được $\qty{0.74}{m}$ rồi dừng, ở thời điểm $\qty{74}{ms}$. Các kĩ sư thử nghiệm va chạm cho gia tốc theo đơn vị $g$, ở đây $g$ là gia tốc rơi tự do chuẩn, $g_\mathrm{n} = \const{g_n}$. Gia tốc hãm 20 $g$ là gấp 20 lần giá trị đó, khoảng $\qty{196}{m/s^2}$.

::: figure fig:saf-crash-pulse {fig=b1-12-crash-pulse width=1}
Gia tốc hãm của khoang xe trong vụ va chạm ở @fig:saf-opening, là trung bình của bốn gia tốc kế [@nhtsa10146]. (a) Theo thời gian sau khi chạm tường. Đường nét đứt là giá trị trung bình trong $\qty{74}{ms}$ của lần dừng, 21,9 $g$. (b) Theo quãng đường khoang xe đi được. Hình chữ nhật tô màu có cùng diện tích với phần dưới đường cong tới $\qty{0.74}{m}$. Chiều cao của nó là giá trị trung bình theo quãng đường, 17,3 $g$.
:::

::: example ex:saf-car-mean (Gia tốc hãm trung bình của xe)
Dùng @fig:saf-crash-pulse để tìm gia tốc hãm trung bình của khoang xe theo quãng đường và theo thời gian. So sánh cả hai với giá trị cực đại.

*Ước lượng.* Mất tốc độ $\qty{16}{m/s}$ trong $\qty{0.075}{s}$ cho khoảng $\qty{210}{m/s^2}$, gần 21 $g$. Trên $\qty{0.75}{m}$, @eq:saf-mean-decel cho $256/1{,}5 \approx \qty{170}{m/s^2}$, gần 17 $g$.

*Lời giải.* Theo quãng đường, @eq:saf-mean-decel cho
$$ \bar a = \frac{(\qty{15.86}{m/s})^2}{2 \times \qty{0.74}{m}} = \qty{170}{m/s^2} = 17.3\,g . $$
Theo thời gian, giá trị trung bình là $\qty{15.86}{m/s} / \qty{0.074}{s} = \qty{214}{m/s^2} = 21{,}9\,g$. Đỉnh của đường cong vào khoảng 42 $g$, ở thời điểm $\qty{64}{ms}$.

*Kiểm tra.* Hai giá trị trung bình khác nhau, và cả hai đều đúng. Gia tốc hãm lớn nhất vào cuối lần dừng, khi xe đã chậm. Lúc đó mỗi mili giây xe đi được rất ít, nên trung bình theo quãng đường coi phần ấy nhẹ hơn trung bình theo thời gian. Công và năng lượng dùng trung bình theo quãng đường. Xung lượng dùng trung bình theo thời gian. Giá trị cực đại gấp khoảng hai lần mỗi giá trị trung bình.
:::

17 $g$ lớn cỡ nào? Một người $\qty{70}{kg}$ dừng cùng khoang xe cần một lực trung bình $70 \times \qty{170}{m/s^2} = \qty{11.9}{kN}$, bằng trọng lượng của hơn một tấn. Dây an toàn và túi khí có thể tạo ra lực đó trong một phần mười giây. Con người chịu được lực ấy.

## Đầu xe cứng và đầu xe mềm

Độ cứng của đầu xe quyết định xung va chạm như thế nào? Một mô hình đơn giản coi đầu xe là một lò xo có độ cứng $k$ bị bức tường nén lại. Đây chỉ là phác thảo của thép thật, vốn gập lại với lực đều hơn. Nhưng nó cho thấy các con số thay đổi theo nhau ra sao.

::: derivation der:saf-spring-front (Chiếc xe có đầu là một lò xo)
Một chiếc xe khối lượng $m$ va vào tường với tốc độ $v_0$, và đầu xe hoạt động như một lò xo có độ cứng $k$. Đầu xe dừng xe lại khi năng lượng tích trong nó bằng động năng, $\tfrac12 k d^2 = \tfrac12 m v_0^2$. Vậy độ bẹp là $d = v_0\sqrt{m/k}$. Lực lớn nhất khi bẹp hết, bằng $kd$, nên gia tốc hãm cực đại là
$$ a_\mathrm{max} = \frac{kd}{m} = \frac{v_0^2}{d} . $$ {#eq:saf-spring-peak}
Xe chuyển động như một vật gắn vào lò xo, với tần số góc $\omega = \sqrt{k/m}$. Nó dừng sau một phần tư chu kì, ở thời điểm $t_\mathrm{s} = \pi/(2\omega) = \pi d/(2 v_0)$.
:::

Giá trị cực đại gấp đôi giá trị trung bình của @eq:saf-mean-decel, vì lò xo đẩy mạnh nhất ở cuối. Với chiếc Camry, $d = \qty{0.74}{m}$, mô hình cho cực đại 34,7 $g$ và xe dừng sau $\qty{73}{ms}$. Vụ va chạm thật kéo dài $\qty{74}{ms}$ và đạt cực đại 42 $g$. Lò xo cho đúng thời gian, và cho giá trị cực đại sai không quá một phần năm.

Bây giờ làm đầu xe cứng gấp bốn lần. Độ bẹp giảm một nửa, còn $\qty{0.37}{m}$. Giá trị cực đại tăng gấp đôi, lên 69 $g$, và lần dừng chỉ mất $\qty{37}{ms}$. @fig:saf-stiff-soft so sánh hai xung. Diện tích dưới hai đường cong bằng nhau, tức là độ biến thiên tốc độ như nhau, vì xung lượng như nhau. Xe cứng ép nó vào một nửa thời gian, với chiều cao gấp đôi.

::: figure fig:saf-stiff-soft {fig=b1-12-stiff-soft width=0.9 interactive=saf-crush}
Xung va chạm theo mô hình lò xo của @der:saf-spring-front cho một chiếc xe va vào tường với tốc độ $\qty{15.86}{m/s}$. Đầu xe mềm bẹp $\qty{0.74}{m}$ dừng xe trong $\qty{73}{ms}$, với cực đại 34,7 $g$. Đầu xe cứng gấp bốn lần bẹp $\qty{0.37}{m}$ và đạt cực đại 69 $g$. Đường cong mảnh là xung đo được của @fig:saf-crash-pulse.
:::

Xe không thể mềm ở mọi chỗ. Người ngồi trong xe cần khoảng trống, và động cơ hay bánh xe bị đẩy vào chân sẽ làm họ bị thương. Vì vậy xe được làm thành hai phần, như @fig:saf-cell cho thấy. Đầu xe và đuôi xe là các vùng biến dạng, mềm và dài. Quanh các ghế ngồi là một khoang cứng bằng thép chắc, được làm để giữ nguyên hình dạng. Đầu xe gập lại để khoang cứng không phải gấp. Sau thử nghiệm va chạm, đầu chiếc Camry ngắn đi hơn nửa mét. Thế nhưng cả hai cửa trước vẫn đóng trong lúc va chạm và mở bình thường sau đó [@mga2017camry].

::: figure fig:saf-cell {fig=b1-12-cell width=0.9}
Phác hoạ một chiếc xe nhìn từ bên cạnh, không theo tỉ lệ. Đầu xe và đuôi xe là các vùng biến dạng, gập lại khi va chạm. Khoang cứng quanh các ghế giữ nguyên hình dạng, nên người bên trong vẫn còn chỗ của mình.
:::

## Bên trong xe: dây an toàn và túi khí

Người trong xe không được bắt vít vào xe. Khi xe va vào tường, người không thắt dây an toàn vẫn tiếp tục chuyển động với tốc độ $\qty{15.86}{m/s}$, theo định luật I, trong khi khoang xe chậm lại quanh họ. Lấy khoảng cách $\qty{0.5}{m}$ giữa ngực người lái và vô lăng. Tích phân của xung đo được cho biết khoang xe tụt lại sau thân người $\qty{0.5}{m}$ ở thời điểm $\qty{79}{ms}$. Lúc đó xe đã dừng và đang lùi lại với tốc độ $\qty{1.3}{m/s}$. Vậy ngực đập vào vô lăng với tốc độ $\qty{17.2}{m/s}$, tức là $\qty{62}{km/h}$, nhanh hơn tốc độ xe va vào tường. Nó dừng lại trong vài xentimét mà vô lăng và xương sườn có thể lún. Trên $\qty{10}{cm}$, @eq:saf-mean-decel cho giá trị trung bình 150 $g$.

Dây an toàn làm lần dừng khác đi. Nó giữ thân người vào khoang xe ngay từ đầu, nên thân người cùng hưởng độ bẹp của đầu xe. Và dây an toàn giãn ra, nên thân người tiến về phía trước nhiều hơn khoang xe một chút. @fig:saf-belt-v cho tốc độ của khoang xe và của ngực hình nộm người lái, lấy từ bộ dữ liệu thứ hai. Hình nộm mô phỏng một người đàn ông cỡ trung bình, có thắt dây an toàn, với một túi khí trong vô lăng và một túi khí thứ hai ở đầu gối [@mga2017camry].

::: figure fig:saf-belt-v {fig=b1-12-belt-v width=0.9}
Tốc độ của khoang xe và của ngực hình nộm người lái có thắt dây an toàn trong vụ va chạm ở @fig:saf-opening, lấy từ tích phân các gia tốc đo được [@nhtsa10146]. Ngực bắt đầu chậm lại vào khoảng $\qty{25}{ms}$ và dừng ở $\qty{88}{ms}$, sau khoang xe $\qty{14}{ms}$. Đường nét đứt là mô hình một người không thắt dây an toàn, giữ nguyên tốc độ va chạm cho tới khi ngực gặp vô lăng ở phía trước $\qty{0.5}{m}$.
:::

::: example ex:saf-belt-force (Lực của dây an toàn)
Ngực hình nộm người lái dừng $\qty{88}{ms}$ sau khi chạm tường, sau khi đi được $\qty{0.98}{m}$. Tìm gia tốc hãm trung bình của nó trên quãng đường đó, và lực trung bình lên một người $\qty{70}{kg}$ chuyển động giống như vậy. So sánh lực đó với trọng lượng.

*Ước lượng.* Quãng đường khoảng $\qty{1}{m}$, nên @eq:saf-mean-decel cho khoảng $256/2 = \qty{130}{m/s^2}$, gần 13 $g$. Với $\qty{70}{kg}$, lực vào khoảng $\qty{9}{kN}$.

*Lời giải.*
$$ \bar a = \frac{(\qty{15.86}{m/s})^2}{2 \times \qty{0.98}{m}} = \qty{128}{m/s^2} = 13.1\,g . $$
Lực trung bình trong lần dừng là $\qty{70}{kg} \times \qty{128}{m/s^2} = \qty{9.0}{kN}$. Trọng lượng là $\qty{70}{kg} \times \const{g_n} = \qty{0.69}{kN}$, nên lực gấp 13 lần trọng lượng.

*Kiểm tra.* Khoang xe dừng trong $\qty{0.74}{m}$, với giá trị trung bình 17,3 $g$. Thân người được thêm $\qty{0.24}{m}$ nhờ dây an toàn giãn và túi khí, và giá trị trung bình của nó giảm một phần tư. Giá trị cực đại thì lớn hơn: gia tốc kế ở ngực đo được 39 $g$ ở thời điểm $\qty{80}{ms}$. Xương sườn lõm vào $\qty{23}{mm}$, trong khi giới hạn của thử nghiệm là $\qty{63}{mm}$ [@mga2017camry].
:::

@fig:saf-belt-fbd vẽ các lực tác dụng lên một người thắt dây an toàn trong lúc xe dừng. Hai đai của dây an toàn kéo hông và ngực về phía sau, và túi khí đẩy ngực và đầu về phía sau. Cùng nhau chúng làm người đó dừng lại. Trọng lượng và lực đẩy của ghế nhỏ hơn nhiều so với chúng. Thử nghiệm này không đo lực chia cho các đai và túi khí như thế nào, vì dây an toàn không được gắn cảm biến lực [@mga2017camry].

::: figure fig:saf-belt-fbd {fig=b1-12-belt-fbd width=0.8}
Giản đồ lực của người lái thắt dây an toàn trong lúc xe dừng, khi xe đang chạy sang phải. Đai hông và đai vai kéo thân người về phía sau, và túi khí đẩy ngực và đầu về phía sau. Phần lực của mỗi thứ không được đo, nên ba mũi tên của chúng không theo tỉ lệ. Tổng của chúng được vẽ bằng 13 lần trọng lượng $m\mathbf{g}$, giá trị trung bình của @ex:saf-belt-force. Trọng lượng và lực của ghế $\mathbf{N}$ được vẽ theo cùng tỉ lệ đó.
:::

Dây an toàn làm ba việc. Nó làm thân người dừng cùng khoang xe, nên vùng biến dạng cũng có tác dụng cho thân người. Nó trải lực lên các xương chắc của hông và ngực. Và độ giãn của nó thêm một chút quãng đường. Túi khí thêm một chỗ dừng mềm cho đầu, phần mà không dây an toàn nào giữ được.

::: check chk:saf-crumple
1. Một chiếc xe va vào tường với tốc độ $\qty{36}{km/h}$, và khoang xe đi được $\qty{0.50}{m}$ rồi dừng. Tìm gia tốc hãm trung bình theo quãng đường, tính theo đơn vị $g$.
2. Trong mô hình lò xo, độ cứng của đầu xe tăng gấp đôi. Độ bẹp và gia tốc hãm cực đại thay đổi bao nhiêu lần?
3. Vì sao một người không thắt dây an toàn có thể đập vào vô lăng với tốc độ lớn hơn tốc độ xe va vào tường?
:::
