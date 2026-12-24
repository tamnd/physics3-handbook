---
title: Một ngọn núi có thể cao đến đâu?
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/02-phe-mountains.md
source_hash: "a2e56148"
translator: agent:f1
reviewed_by: ""
---

Một ngọn núi ép lên lớp đá dưới nó. Núi càng cao thì áp suất càng lớn, và ở một độ cao nào đó, đá ở chân núi không chịu nổi. Nó chảy sang hai bên, và ngọn núi lún xuống cho đến khi áp suất lại đủ nhỏ. Mục này tìm độ cao đó và kiểm tra nó với các ngọn núi cao nhất của mười một thiên thể trong hệ Mặt Trời.

## Áp suất ở chân núi

Hãy lấy một cột đá có độ cao $h$ và khối lượng riêng $\rho$, trên một thiên thể có gia tốc trọng trường $g$ ở bề mặt. Trọng lượng của nó trên một đơn vị diện tích đáy là áp suất
$$ p = \rho g h , $$ {#eq:phe-column-pressure}
cùng định luật như với một cột nước. Đá chịu được áp suất đến một giới hạn $\sigma_\mathrm{y}$, gọi là **giới hạn chảy**. Trên giới hạn đó, đá bị nghiền vỡ hoặc chảy. Vậy một ngọn núi chỉ đứng vững khi $\rho g h \le \sigma_\mathrm{y}$, và từ cận này
$$ h \le h_\mathrm{max} = \frac{\sigma_\mathrm{y}}{\rho g} . $$ {#eq:phe-hmax}
Với cùng một loại đá, $h_\mathrm{max}$ tỉ lệ với $1/g$. Một hành tinh có trọng trường bằng một nửa của chúng ta có thể mang những ngọn núi cao gấp đôi. @fig:phe-column cho thấy cột đá và áp suất ở chân của nó.

::: figure fig:phe-column {fig=f1-11-column width=0.8}
Một cột đá có độ cao $h$ trên mặt đất của một thiên thể có gia tốc trọng trường $g$. Trọng lượng của cột, $\rho g h$ trên mỗi đơn vị diện tích đáy, ép lên lớp đá dưới nó. Ở nơi áp suất này lớn hơn giới hạn chảy $\sigma_\mathrm{y}$, đá ở chân cột chảy sang hai bên.
:::

Đá granit có khối lượng riêng $\qty{2700}{kg/m^3}$. Dưới máy ép trong phòng thí nghiệm, nó vỡ ở $\qty{1e8}{Pa}$ đến $\qty{3e8}{Pa}$. Đá nằm sâu trong núi bị giữ chặt từ hai bên, và điều đó làm nó bền hơn. Hãy lấy $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ làm giá trị tròn cho đá bền.

::: example ex:phe-earth-peak (Ngọn núi cao nhất trên Trái Đất và trên Sao Hỏa)
Hãy tìm $h_\mathrm{max}$ trên Trái Đất và trên Sao Hỏa cho đá có $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ và $\rho = \qty{2700}{kg/m^3}$.

*Dữ liệu vào.* $g = \const{g}$ trên Trái Đất. Trên Sao Hỏa, $g = GM/R^{2} = \qty{3.72}{m/s^2}$, từ khối lượng và bán kính trong `nasa-planets`.

*Trái Đất.* Theo @eq:phe-hmax, $h_\mathrm{max} = \qty{3e8}{Pa}/(\qty{2700}{kg/m^3} \times \const{g}) = \qty{11.3}{km}$.

*Sao Hỏa.* Đá như nhau, nên $h_\mathrm{max}$ tăng theo tỉ số của hai gia tốc trọng trường, 2,64. Nó bằng 30 km.

*Kiểm tra.* Mauna Kea cao 10,2 km tính từ đáy đại dương, và Olympus Mons cao 21,9 đến 26 km tính từ chân [@wikipeaks2026]. Cả hai đều nằm dưới cận và gần cận. Giới hạn chảy chỉ được biết trong phạm vi hệ số hai, nên cận cũng vậy.
:::

## Các ngọn núi của hệ Mặt Trời

Bộ dữ liệu `planet-peaks` cho ngọn núi cao nhất, từ chân đến đỉnh, trên mười một thiên thể. Ở nơi nguồn cho một khoảng độ cao, bộ dữ liệu giữ khoảng đó. Với khối lượng và bán kính trong `nasa-planets`, mỗi thiên thể có gia tốc trọng trường $g = GM/R^{2}$. @fig:phe-peaks vẽ độ cao theo $1/g$ trên các trục logarit. Đường thẳng là @eq:phe-hmax cho đá bền. Trên các trục logarit, nó là một đường thẳng có hệ số góc 1.

::: figure fig:phe-peaks {fig=f1-11-peaks width=1 interactive=phe-mountain-gravity}
Ngọn núi cao nhất từ chân đến đỉnh trên mười một thiên thể, theo nghịch đảo của gia tốc trọng trường ở bề mặt, trên các trục logarit, từ `planet-peaks` và `nasa-planets`. Điểm đặc là các thiên thể bằng đá, điểm rỗng là các thiên thể bằng băng và đá. Các thanh cho khoảng độ cao trong nguồn, và một mũi tên hướng xuống đánh dấu một độ cao được cho như một giới hạn trên. Đường thẳng là cận $\sigma_\mathrm{y}/(\rho g)$ cho đá bền.
:::

Cả mười một đỉnh đều nằm dưới đường thẳng, nên cận đúng. Nhưng chỉ có Trái Đất và Sao Hỏa đến gần nó, ở 0,90 và 0,73 của cận. Sao Kim đạt một nửa cận, còn Io một phần tư. Mặt Trăng và Sao Thủy đạt một phần mười, còn Vesta và các thiên thể băng chưa tới một phần hai mươi. Cận cho biết một ngọn núi có thể cao đến đâu, chứ không cho biết nó cao bao nhiêu. Cũng phải có cái gì đó xây nên ngọn núi. Trên Trái Đất, Sao Kim, Sao Hỏa và Io, núi lửa chất dung nham thành đống, và vỏ bị đẩy lên thành các dãy núi. Mặt Trăng và Sao Thủy đã nguội từ hàng tỉ năm, và núi của chúng là vành của các hố va chạm cũ. Băng chảy dưới một ứng suất nhỏ hơn đá, nên cận của các thiên thể băng nằm thấp hơn nhiều so với đường thẳng. Với Vesta, cận lớn hơn chính thiên thể, và phần cuối của mục này bàn xem điều đó có nghĩa là gì.

## Khi nào một thiên thể có dạng tròn

Một thiên thể lớn có dạng tròn vì trọng trường của nó san phẳng mọi thứ nhô ra quá xa. Một thiên thể nhỏ có thể giữ một hình dạng không đều, như một củ khoai tây. Ranh giới nằm ở đâu? Hãy cho ngọn núi cao nhất bằng chính bán kính $R$ của thiên thể.

::: derivation der:phe-round (Bán kính tại đó một thiên thể trở nên tròn)
Một thiên thể có khối lượng riêng đều $\rho$ có khối lượng $\frac{4}{3}\pi\rho R^{3}$, nên gia tốc trọng trường ở bề mặt của nó là
$$ g = \frac{GM}{R^{2}} = \frac{4}{3}\pi G \rho R . $$
Thay vào @eq:phe-hmax:
$$ \frac{h_\mathrm{max}}{R} = \frac{3\sigma_\mathrm{y}}{4\pi G \rho^{2} R^{2}} . $$ {#eq:phe-h-over-r}
Tỉ số giảm theo $1/R^{2}$. Nó bằng 1 ở bán kính
$$ R_\mathrm{round} = \sqrt{\frac{3\sigma_\mathrm{y}}{4\pi G\rho^{2}}} . $$ {#eq:phe-round}
:::

Với $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ và $\rho = \qty{2700}{kg/m^3}$, @eq:phe-round cho $R_\mathrm{round} = \qty{380}{km}$. Một thiên thể bằng đá nhỏ hơn nhiều so với bán kính này có thể giữ mọi hình dạng, còn một thiên thể lớn hơn nhiều phải gần tròn. Tiểu hành tinh Vesta, với bán kính trung bình 261 km, nằm dưới giới hạn. Theo `planet-peaks`, ba trục của nó là 569 km, 554 km và 452 km. Đỉnh trung tâm của hố va chạm lớn nhất trên nó cao 20 đến 22 km. Ceres, với 470 km, nằm trên giới hạn và có dạng tròn. @fig:phe-round cho @eq:phe-h-over-r cùng với các đỉnh cao nhất của `planet-peaks`, tính theo phần của bán kính thiên thể của chúng.

::: figure fig:phe-round {fig=f1-11-round width=0.8}
Độ cao của một ngọn núi tính theo phần của bán kính thiên thể của nó, theo bán kính, trên các trục logarit. Đường thẳng là cận của @eq:phe-h-over-r cho đá bền. Nó cắt 1 ở 380 km. Các điểm là các đỉnh cao nhất của `planet-peaks`, đặc cho đá và rỗng cho băng, với các thanh cho khoảng độ cao.
:::

::: check chk:phe-mountains
1. Một hành tinh có gia tốc trọng trường $\qty{5}{m/s^2}$ và được làm bằng granit. Hãy tìm $h_\mathrm{max}$.
2. Một thiên thể băng có khối lượng riêng bằng một phần ba và giới hạn chảy bằng một phần trăm của đá. Theo @eq:phe-round, $R_\mathrm{round}$ thay đổi thế nào?
3. Tại sao ngọn núi cao nhất của Mặt Trăng nằm thấp hơn nhiều so với cận của nó?
:::
