---
title: Phổ điện từ và các nguồn của nó
source: content/E1-electricity-and-magnetism/13-em-waves/05-emw-spectrum.md
source_hash: "3965fabc"
translator: agent:e1ch13
reviewed_by: ""
---

Hãy chĩa điều khiển tivi vào camera của một chiếc điện thoại rồi bấm một nút. Với nhiều điện thoại, màn hình cho thấy một đốm sáng nhấp nháy, trong khi nhìn thẳng vào điều khiển bạn chẳng thấy gì. Bóng đèn nhỏ trong đó phát tia hồng ngoại, một sóng hơi quá dài đối với mắt. Sóng vô tuyến, hồng ngoại, ánh sáng và tia X tuân theo cùng những phương trình và truyền với cùng tốc độ. Chúng chỉ khác nhau ở bước sóng, và bước sóng quyết định một sóng được tạo ra thế nào, được thu thế nào và làm gì với vật chất. Mục này xếp các sóng theo bước sóng, chỉ ra cách một ăng ten tạo ra chúng, và chỉ ra những sóng nào đi qua được không khí.

## Từ sóng vô tuyến đến tia gamma

**Phổ điện từ** là toàn bộ dải các sóng điện từ, xếp theo tần số hoặc theo bước sóng. @fig:emw-opening cho thấy nó trên một thang, và bảng dưới đây gọi tên các vùng. Ranh giới giữa các vùng là quy ước, và các vùng kề nhau chồng lên nhau.

| Vùng | Bước sóng | Tần số | Vài nguồn | Vài dụng cụ thu |
| --- | --- | --- | --- | --- |
| vô tuyến | trên \qty{30}{cm} | dưới \qty{1}{GHz} | dòng điện trong ăng ten, sét, sao xung | ăng ten |
| vi sóng | \qty{30}{cm} đến \qty{1}{mm} | \qty{1}{GHz} đến \qty{300}{GHz} | lò vi sóng, điện thoại, radar, vũ trụ sơ khai | ăng ten, chảo thu |
| hồng ngoại | \qty{1}{mm} đến \qty{700}{nm} | \qty{300}{GHz} đến \qty{430}{THz} | vật ấm, phân tử dao động | camera nhiệt, làn da |
| nhìn thấy | \qty{700}{nm} đến \qty{400}{nm} | \qty{430}{THz} đến \qty{750}{THz} | Mặt Trời, đèn, nguyên tử | mắt, camera |
| tử ngoại (UV) | \qty{400}{nm} đến \qty{10}{nm} | \qty{750}{THz} đến \qty{30}{PHz} | Mặt Trời, tia lửa điện, nguyên tử | tế bào quang điện, làn da |
| tia X | \qty{10}{nm} đến \qty{10}{pm} | \qty{30}{PHz} đến \qty{30}{EHz} | electron nhanh đập vào kim loại | phim, cảm biến bán dẫn |
| tia gamma | dưới \qty{10}{pm} | trên \qty{30}{EHz} | hạt nhân | máy đếm |

Mắt chỉ thấy từ \qty{400}{nm} đến \qty{700}{nm}, chưa tới hai lần về bước sóng, trong một phổ trải dài hơn mười tám bậc của mười.

## Các điện tích có gia tốc

Cái gì tạo ra một sóng? Một điện tích đứng yên có trường $\mathbf{E}$ không đổi (Chương 2). Một dòng điện không đổi có trường $\mathbf{B}$ không đổi (Chương 8). Không cái nào phát ra sóng. Một sóng cần các trường biến thiên, và các trường biến thiên cần các điện tích tăng tốc, giảm tốc hoặc đổi hướng: các điện tích có gia tốc. Tập E4, Điện động lực học, chỉ ra rằng trường của một điện tích có gia tốc có một phần chỉ giảm theo $1/r$, và phần này mang năng lượng đi mãi mãi. Trong tia lửa điện của [Hertz]{.idx key="Hertz, Heinrich"}, các điện tích chạy tới chạy lui giữa hai thanh khoảng một trăm triệu lần mỗi giây. Trong một ống tia X, các electron nhanh dừng lại trong một bia kim loại trong một phần rất nhỏ của một nanô giây. Nguyên tử, phân tử và hạt nhân cũng phát sóng khi chúng nhảy từ một trạng thái sang trạng thái khác, và Tập Q1 giải thích vì sao.

## Ăng ten lưỡng cực

Muốn phát một sóng đều đặn, các điện tích phải đổi chiều hết lần này đến lần khác. Một ăng ten lưỡng cực làm được điều đó. Nó là một thanh kim loại thẳng, cắt ở giữa và được cấp một điện áp xoay chiều ở đó. Điện tích chạy lên chạy xuống dọc thanh. Ở một thời điểm, đầu trên dương và đầu dưới âm; nửa chu kì sau thì ngược lại. Thanh là một lưỡng cực điện (Chương 2) có mômen dao động theo $p_0\cos\omega t$.

Gần thanh, các đường sức của $\mathbf{E}$ bắt đầu ở đầu dương và kết thúc ở đầu âm, như với một lưỡng cực tĩnh. Mỗi lần các điện tích đổi chiều, các đường sức gần thanh thắt lại và khép kín, và các vòng kín đi ra ngoài với tốc độ $c$ (@fig:emw-dipole-lines). Ở cách thanh vài bước sóng, các vòng là các đỉnh của một sóng. Ở đó, $\mathbf{E}$ nằm trong mặt phẳng chứa thanh và vuông góc với đường thẳng nối thanh với điểm đang xét; $\mathbf{B}$ vòng quanh thanh, và $\mathbf{E}\times\mathbf{B}$ hướng ra xa nó.

::: figure fig:emw-dipole-lines {fig=e1-13-dipole-lines width=1 interactive=dipole-antenna}
Các đường sức của $\mathbf{E}$ quanh một ăng ten lưỡng cực ngắn ở tâm, tính cho một thời điểm. Ăng ten thẳng đứng và mặt phẳng trang giấy chứa nó. Các đường tròn xám cách ăng ten một và hai bước sóng. Hãy dõi theo một vòng kín của đường sức khi nó đi ra ngoài.
:::

Tập E4 suy ra trường ở xa một ăng ten ngắn. Độ lớn của nó, ở khoảng cách $r$ và góc $\theta$ so với thanh, tỉ lệ với $\sin\theta/r$, nên cường độ tỉ lệ với $\sin^2\theta/r^2$. Từ đó có ba điều.

- Không có sóng nào đi ra dọc theo thanh, nơi $\sin\theta = 0$. Sóng mạnh nhất theo hướng vuông góc với thanh (@fig:emw-dipole-pattern).
- $\mathbf{E}$ nằm trong mặt phẳng chứa thanh: sóng phân cực dọc theo thanh. Một thanh thu hoạt động tốt nhất khi nó song song với $\mathbf{E}$, nên một ăng ten thu phải song song với ăng ten phát.
- Cường độ giảm theo $1/r^2$, nên công suất qua một mặt cầu bao quanh thanh như nhau với mọi bán kính. Năng lượng rời ăng ten cứ thế đi tiếp. Gần thanh, trường còn có những phần giảm theo $1/r^2$ và $1/r^3$; chúng mang năng lượng ra rồi lại vào trong mỗi chu kì, và không phần nào rời đi mãi mãi.

::: figure fig:emw-dipole-pattern {fig=e1-13-dipole-pattern width=0.75}
Cường độ ở xa một ăng ten thẳng đứng ngắn theo hướng, vẽ thành khoảng cách tính từ tâm: một vành không có lỗ dọc theo trục của thanh. Các mũi tên cho thấy $\mathbf{E}$ vuông góc với đường nhìn, trong mặt phẳng chứa thanh. Cường độ bằng một nửa giá trị lớn nhất của nó ở đâu?
:::

Một thanh phát và thu tốt nhất khi chiều dài của nó khoảng nửa bước sóng. Khi đó các điện tích chạy dọc thanh nhịp nhàng với sóng, như một chiếc xích đu được đẩy đúng lúc. Một đài FM ở \qty{100}{MHz} dùng một ăng ten nửa sóng dài \qty{1.5}{m}. Một điện thoại ở vài gigahéc có các ăng ten dài vài xentimét bên trong vỏ.

## Các cửa sổ của không khí

Từ mặt đất bạn nhìn thấy các ngôi sao, vậy không khí cho ánh sáng nhìn thấy đi qua. Phần lớn còn lại của phổ thì bị nó hấp thụ (@fig:emw-windows). [Ozon]{.idx key="ozon" sub="hấp thụ tử ngoại"}, oxi và nitơ hấp thụ toàn bộ tử ngoại dưới khoảng \qty{300}{nm}, và cùng với nó là tia X và tia gamma. Hơi nước và cacbon đioxit hấp thụ phần lớn hồng ngoại. Còn lại hai cửa sổ rộng: cửa sổ nhìn thấy, từ khoảng \qty{300}{nm} đến \qty{1}{\mu m}, và cửa sổ vô tuyến, từ khoảng \qty{1}{cm} đến khoảng \qty{20}{m}. Các sóng dài hơn bị [tầng điện li]{.idx} phản xạ, đó là lớp khí mang điện ở rất cao trên mặt đất, và nhờ vậy sóng vô tuyến ngắn đi vòng được quanh Trái Đất. Vì thế các nhà thiên văn quan sát bầu trời bằng ánh sáng và bằng sóng vô tuyến từ mặt đất, và họ đưa các kính thiên văn tia X, tử ngoại và hồng ngoại xa lên không gian.

::: figure fig:emw-windows {fig=e1-13-windows width=1}
Phần ánh sáng từ không gian đến được mặt đất, theo bước sóng. Đường cong là một phác họa: đường cong thật có nhiều vạch hẹp. Không khí cho qua hai cửa sổ rộng, ánh sáng nhìn thấy và vô tuyến, và vài cửa sổ hẹp trong vùng hồng ngoại. Các nhãn dưới đường cong gọi tên thứ chặn phần còn lại.
:::

Mắt hoạt động bên trong cửa sổ nhìn thấy, nơi ánh nắng mạnh nhất. Tập E3, Quang học, theo ánh sáng nhìn thấy qua các thấu kính và các khe. Ở đầu ngắn của phổ, bức tranh sóng không còn đủ. Tập Q1, Vật lí hiện đại, chỉ ra rằng năng lượng của một sóng tần số $f$ đến thành từng gói $hf$, và rằng tia X và tia gamma thường hành xử như các hạt.

::: check chk:emw-spectrum
1. Một lò vi sóng hoạt động ở \qty{2.45}{GHz}. Bước sóng của nó là bao nhiêu, và nó thuộc vùng nào?
2. Một ăng ten thẳng đứng đặt trên một ngọn đồi. Nó không phát sóng theo hướng nào?
3. Vì sao một kính thiên văn tia X phải bay bên trên lớp không khí?
4. Một ăng ten nửa sóng cho Wi-Fi ở \qty{2.4}{GHz} dài bao nhiêu?
:::
