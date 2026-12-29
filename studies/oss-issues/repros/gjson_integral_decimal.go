package main
import ("fmt"; "math/big"; "github.com/tidwall/gjson")

func main() {
 for _, s := range []string{"9007199254740993","9007199254740993.0","9.007199254740993e15","42.0"} {
  j := "{\"n\":"+s+"}"
  r := gjson.Get(j,"n")
  want,_ := new(big.Rat).SetString(s)
  fmt.Printf("%s valid=%v raw=%s want=%v Int=%d Uint=%d\n",s,gjson.Valid(j),r.Raw,want.Num(),r.Int(),r.Uint())
 }
}
