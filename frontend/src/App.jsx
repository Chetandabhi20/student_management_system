import { useEffect, useState } from 'react';
import './App.css';
import axios from 'axios';

//map(),fillter() and reduse() these three are very important methods

function App(){

  const [students, setStudents ] = useState([])
  


  //creating varibles to store the student record.
  const [id,setID]=useState('')
  const [name,setName]=useState('')
  const [course,setCourse]=useState('')

  console.log(id,name,course)


  async function fetchAllStudents(){
    const response = await axios.get('http://127.0.0.1:8000/students')
    const result = response.data
    setStudents(result)
  }



  // useEffect(function,Array)
  useEffect(()=> {
    fetchAllStudents()
  },[])


  function saveID(event){
    setID(event.target.value)
  }
  function saveName(event){
    setName(event.target.value)
  }
  function saveCourse(event){
    setCourse(event.target.value)
  }






  return (
   <div className="container">
    <h1>Student Management System</h1>
    <form className="student-form">
      <input type="number" placeholder="ID" onChange={saveID}/>
      <input type="text" placeholder="Name" onChange={saveName}/>
      <input type="text" placeholder="Course" onChange={saveCourse}/>
      <button>Submit</button>
    </form>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Course</th>
          <th>Edit</th>
          <th>Delete</th>
        </tr>
      </thead>
      <tbody>
        { students.map((s)=>{
          return(
            <tr>
              <td>{s.id}</td>
              <td>{s.name}</td>
              <td>{s.course}</td>
              <td><button className='edit-btn'>Edit</button></td>
              <td><button className='delete-btn'>Delete</button></td>
            </tr>
          )
        }) }
      </tbody>
    </table>
   </div>
  )
}

export default App;